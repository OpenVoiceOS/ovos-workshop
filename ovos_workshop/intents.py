import re
import time
from os.path import exists
from pathlib import Path
from threading import RLock
from typing import Dict, List, Optional, Set
import warnings
from ovos_bus_client.message import Message, dig_for_message
from ovos_bus_client.session import SessionManager
from ovos_bus_client.util import get_mycroft_bus
from ovos_config import Configuration
from ovos_utils.log import LOG, log_deprecation

# OVOS-INTENT-4 keyword-intent definition primitives, re-exported from ovos-spec-tools.
from ovos_spec_tools import (Intent, IntentBuilder, open_intent_envelope,
                             SpecMessage, INTENT_FILE_SUFFIX,
                             declared_slot_types, declared_slots,
                             inline_keywords, expand, MalformedTemplate)
from ovos_spec_tools.expansion import strip_type_prefixes
from ovos_spec_tools.resources import read_resource_file

from ovos_workshop.decorators import ContextGate, check_required_slots
from ovos_workshop.version import VERSION_MAJOR

# Deprecated adapt/padatious shims are removed in the next MAJOR release.
_DEPRECATION_VERSION = f"{VERSION_MAJOR + 1}.0.0"

# OVOS-INTENT-1 §4.3: bound on inline <name> vocabulary size.
_MAX_INLINE_VOCAB_VALUES = 100


def _drop_malformed_samples(samples: List[str], name: str, lang: str,
                            skill_id: str) -> List[str]:
    """Skip-and-warn sample lines that are not valid OVOS-INTENT-1 templates,
    so one broken locale line cannot abort the whole registration.

    ``<name>`` vocabulary references resolve downstream at match time; they
    are replaced by a literal placeholder for validation only, and the
    returned samples keep the original lines.
    """
    valid = []
    for sample in samples:
        try:
            expand(re.sub(r"<\s*([a-z0-9_]+)\s*>", "placeholder", sample))
            valid.append(sample)
        except MalformedTemplate as err:
            LOG.warning(f"Skipping malformed template line in '{name}' "
                        f"(skill_id={skill_id}, lang={lang}): "
                        f"{sample!r} ({err})")
    return valid


def _legacy_warn(msg, version=_DEPRECATION_VERSION):
    """Standard deprecation warning for legacy engine-API methods."""
    log_deprecation(msg, version)
    warnings.warn(msg, DeprecationWarning, stacklevel=3)


_add_context_legacy_warned = False


def _legacy_warn_add_context_once():
    """`_legacy_warn` for the `add_context`/`remove_context` compat emit,
    once per process: it is on the path of every `set_context` and
    `remove_context` call, where a warning per call is noise."""
    global _add_context_legacy_warned
    if _add_context_legacy_warned:
        return
    _add_context_legacy_warned = True
    _legacy_warn("add_context/remove_context (the adapt-engine "
                 "session.context field) is a pre-OVOS-CONTEXT-1 compat "
                 "path kept for orchestrators that still consume it")


class _AdaptIntentApi:
    """Adapt engine protocol — delete when Adapt support is dropped."""

    def __init__(self, iface: "IntentServiceInterface"):
        self._iface = iface
        # Legacy ``register_vocab`` emits waiting for an adapt intent that
        # names their vocabulary, keyed by unmunged vocab name, and the names
        # an intent has referenced already (see emit_legacy_register_vocab).
        self._pending_vocab: Dict[str, list] = {}
        self._vocab_in_use: set = set()

    @property
    def bus(self):
        return self._iface.bus

    @property
    def skill_id(self) -> str:
        return self._iface.skill_id

    # ------------------------------------------------------------------
    #  munging — adapt-era namespace hacks
    # ------------------------------------------------------------------

    @staticmethod
    def to_alnum(skill_id: str) -> str:
        return ''.join(c if c.isalnum() else '_' for c in str(skill_id))

    @staticmethod
    def munge_regex(regex: str, skill_id: str) -> str:
        base = '(?P<' + _AdaptIntentApi.to_alnum(skill_id)
        return base.join(regex.split('(?P<'))

    @staticmethod
    def munge_intent_parser(intent_parser, name, skill_id):
        prefix = str(skill_id) + ':'
        intent_parser.name = name if name.startswith(prefix) else prefix + name
        sid = _AdaptIntentApi.to_alnum(skill_id)
        intent_parser.requires = [
            i if i[0].startswith(sid) else (sid + i[0], sid + i[0])
            for i in intent_parser.requires]
        intent_parser.optional = [
            i if i[0].startswith(sid) else (sid + i[0], sid + i[0])
            for i in intent_parser.optional]
        intent_parser.at_least_one = [
            tuple(sid + e.replace(sid, '') for e in group)
            for group in intent_parser.at_least_one]
        intent_parser.excludes = [
            e if e.startswith(sid) else sid + e
            for e in intent_parser.excludes]

    # ------------------------------------------------------------------
    #  legacy bus emits — called by the spec-compliant producer for
    #  dual-emit (see IntentServiceInterface.register_keyword/register_intent)
    # ------------------------------------------------------------------

    def emit_legacy_register_vocab(self, msg: Message, vocab_type: str,
                                   entity: str,
                                   aliases: Optional[List[str]] = None,
                                   lang: str = None):
        """Queue the legacy adapt ``register_vocab`` emit until an adapt
        intent of this skill names the vocabulary.

        Only the adapt engine reads the legacy topic, and only for the
        vocabularies its intents require, while a skill registers every .voc
        it ships: one message per phrase and alias, in every language.
        ``emit_legacy_register_intent`` flushes a vocabulary ahead of the
        intent that names it; once named, later registrations go out at once.
        """
        key = self._iface._unmunge_vocab_name(vocab_type)
        if key in self._vocab_in_use:
            self._send_legacy_register_vocab(msg, vocab_type, entity, aliases, lang)
        else:
            self._pending_vocab.setdefault(key, []).append(
                (msg, vocab_type, entity, list(aliases) if aliases else [], lang))

    def _flush_legacy_vocab(self, intent_parser: object) -> None:
        """Send the queued vocabulary an adapt intent is about to reference.

        The ``ovos.intent.register.keyword`` registration of this intent
        lists every sample of every vocabulary the intent names, for each
        language of ``_spec_keyword_langs``. A queued entry without aliases
        in one of those languages says nothing more, so it is dropped. An
        entry with aliases still goes out, because only the legacy topic
        carries ``alias_of``.
        """
        carried_langs = self._iface._spec_keyword_langs(intent_parser.name,
                                                         intent_parser)
        referenced = [r[0] for r in intent_parser.requires] + \
            [o[0] for o in intent_parser.optional] + \
            [n for group in intent_parser.at_least_one for n in group] + \
            list(intent_parser.excludes)
        for vocab_type in referenced:
            key = self._iface._unmunge_vocab_name(vocab_type)
            self._vocab_in_use.add(key)
            for queued in self._pending_vocab.pop(key, []):
                _msg, _vocab_type, _entity, aliases, lang = queued
                if lang in carried_langs and not aliases:
                    continue
                self._send_legacy_register_vocab(*queued)

    def _send_legacy_register_vocab(self, msg: Message, vocab_type: str,
                                    entity: str,
                                    aliases: Optional[List[str]] = None,
                                    lang: str = None):
        """Emit the legacy adapt ``register_vocab`` topic (entity + aliases).

        `msg` is the caller's stamped copy, with this skill as the producer:
        the adapt engine reads the producer from the context, and the
        ambient message can belong to another component.

        TODO: drop once the adapt pipeline consumes ovos.intent.register.keyword (INTENT-4 §5) directly.
        """
        aliases = aliases or []
        entity_data = {'entity_value': entity,
                       'entity_type': vocab_type,
                       'lang': lang}
        compatibility_data = {'start': entity, 'end': vocab_type}
        self.bus.emit(msg.forward("register_vocab",
                                  {**entity_data, **compatibility_data}))
        for alias in aliases:
            alias_data = {
                'entity_value': alias,
                'entity_type': vocab_type,
                'alias_of': entity,
                'lang': lang}
            compatibility_data = {'start': alias, 'end': vocab_type}
            self.bus.emit(msg.forward("register_vocab",
                                      {**alias_data, **compatibility_data}))

    def emit_legacy_register_intent(self, msg: Message, intent_parser: object,
                                    requires_context: Optional[List[ContextGate]] = None,
                                    excludes_context: Optional[List[ContextGate]] = None):
        """Emit the legacy adapt ``register_intent`` topic.

        TODO: drop once the adapt pipeline consumes ovos.intent.register.keyword (INTENT-4 §5) directly.
        """
        self._flush_legacy_vocab(intent_parser)
        data = dict(intent_parser.__dict__)
        # OVOS-CONTEXT-1 §6/§6.1 gating declarations, unknown-field extensions
        # per INTENT-4 §5.3. They go on the copy: the caller's parser object
        # must not change.
        data['requires_context'] = requires_context or []
        data['excludes_context'] = excludes_context or []
        self.bus.emit(msg.forward("register_intent", data))

    # ------------------------------------------------------------------
    #  adapt bus protocol
    # ------------------------------------------------------------------

    def register_adapt_keyword(self, vocab_type: str, entity: str,
                               aliases: Optional[List[str]] = None,
                               lang: str = None):
        _legacy_warn("register_adapt_keyword is deprecated, "
                     "migrate to spec-compliant keyword registration")
        self._iface.register_keyword(vocab_type, entity, aliases, lang)

    def register_adapt_regex(self, regex: str, lang: str = None):
        """Register a regex intent (adapt-engine only)."""
        _legacy_warn("register_adapt_regex is deprecated; regex intents are "
                     "adapt-engine only and will be removed with the adapt "
                     f"engine in {_DEPRECATION_VERSION}")
        regex = self.munge_regex(regex, self.skill_id)
        msg = dig_for_message() or Message("")
        if "skill_id" not in msg.context:
            msg.context["skill_id"] = self.skill_id
        self.bus.emit(msg.forward("register_vocab",
                                  {'regex': regex, 'lang': lang}))

    def register_adapt_intent(self, name: str, intent_parser: object):
        _legacy_warn("register_adapt_intent is deprecated, "
                     "use register_intent")
        self.munge_intent_parser(intent_parser, name, self.skill_id)
        self._iface.register_intent(name, intent_parser)

    def set_context(self, context: str, word: str, origin: str,
                     original_key: Optional[str] = None,
                     turns_remaining: Optional[int] = None,
                     expires_at: Optional[float] = None,
                     decay: bool = True,
                     message: Optional[Message] = None):
        """Add adapt-engine context (adapt-engine only).

        `context` is the munged (alphanumeric_skill_id + context) legacy
        adapt key, and `original_key` is the unmunged name.

        CONTEXT-1 §5.0: the session is the only context write path. With
        `original_key`, the entry is written into the session bound to the
        current message, so it rides out on what this call emits next (§5.3).
        Without it (the `mycroft.skill.set_cross_context` listener,
        `OVOSSkill.handle_set_cross_context`) there is no session write: only
        the legacy `add_context` message goes out, for the adapt-engine
        `session.context` field.

        `turns_remaining` and `expires_at` are the CONTEXT-1 §2 decay fields.
        An omitted `expires_at` is `now + context.timeout` (minutes, default
        2) from the configuration of the process that makes this call, which
        on a satellite is not the configuration of the orchestrator. With
        `decay=False` it stays omitted, and `add_context` carries the session
        with the entry, so that the orchestrator adds none either.

        `message` is the message whose session takes the write.
        """
        msg = message or dig_for_message() or Message("")
        if "skill_id" not in msg.context:
            msg.context["skill_id"] = self.skill_id
        if original_key is not None:
            session = SessionManager.get(msg)
            if expires_at is None and decay:
                # the decay policy of ovos-core (`context.timeout`), so that
                # a skill-side write and a core-side write expire alike
                context_cfg = Configuration().get('context', {})
                timeout_s = context_cfg.get('timeout', 2) * 60
                expires_at = time.time() + timeout_s if timeout_s > 0 else None
            session.set_intent_context(original_key, word,
                                        scope="private",
                                        owner_id=self.skill_id,
                                        expires_at=expires_at,
                                        turns_remaining=turns_remaining)
        # `add_context` carries the write to the adapt-engine
        # `session.context` field, for orchestrators that predate
        # OVOS-CONTEXT-1.
        _legacy_warn_add_context_once()
        data = {'context': context, 'word': word, 'origin': origin}
        if original_key is not None:
            data['key'] = original_key
            # the owner is the calling skill, not the skill of the dug
            # message: stamp the forward, never the dug message
            out = msg.forward('add_context', data)
            out.context["skill_id"] = self.skill_id
            if not decay:
                out.context["session"] = session.serialize()
            self.bus.emit(out)
            return
        self.bus.emit(msg.forward('add_context', data))

    def remove_context(self, context: str, original_key: Optional[str] = None):
        """Remove adapt-engine context (adapt-only; see set_context).

        CONTEXT-1 §5.0: same session-delegation + legacy compat emit
        as `set_context` above.
        """
        msg = dig_for_message() or Message("")
        if "skill_id" not in msg.context:
            msg.context["skill_id"] = self.skill_id
        if original_key is not None:
            session = SessionManager.get(msg)
            session.remove_intent_context(original_key,
                                           scope="private",
                                           owner_id=self.skill_id)
        _legacy_warn_add_context_once()
        data = {'context': context}
        if original_key is not None:
            data['key'] = original_key
            # as in set_context: stamp the forward, never the dug message
            out = msg.forward('remove_context', data)
            out.context["skill_id"] = self.skill_id
            self.bus.emit(out)
            return
        self.bus.emit(msg.forward('remove_context', data))

    def set_adapt_context(self, context: str, word: str, origin: str):
        _legacy_warn("set_adapt_context is deprecated")
        # `context` here IS the unmunged key; pass it as original_key so
        # the CONTEXT-1 gate is reachable for legacy callers.
        self.set_context(context, word, origin, original_key=context)

    def remove_adapt_context(self, context: str):
        _legacy_warn("remove_adapt_context is deprecated")
        # symmetric with set_adapt_context
        self.remove_context(context, original_key=context)

    # ------------------------------------------------------------------
    #  deprecated lifecycle helpers
    # ------------------------------------------------------------------

    def detach_intent(self, intent_name: str):
        _legacy_warn("detach_intent is deprecated, use remove_intent")
        name = intent_name.split(':')[1]
        self._iface.remove_intent(name)

    def get_intent_names(self):
        _legacy_warn("get_intent_names is deprecated, use intent_names property")
        return self._iface.intent_names


class _PadatiousIntentApi:
    """Padatious engine protocol — delete when Padatious support is dropped."""

    def __init__(self, iface: "IntentServiceInterface"):
        self._iface = iface

    @property
    def bus(self):
        return self._iface.bus

    @property
    def skill_id(self) -> str:
        return self._iface.skill_id

    # ------------------------------------------------------------------
    #  legacy bus emits — called by the spec-compliant producer for
    #  dual-emit (see IntentServiceInterface.register_entity/register_template)
    # ------------------------------------------------------------------

    def emit_legacy_register_entity(self, msg: Message, entity_name: str,
                                     samples: List[str], lang: str,
                                     file_name: str = '',
                                     blacklist: Optional[List[str]] = None):
        """Emit the legacy ``padatious:register_entity`` topic.

        TODO: drop once the padatious pipeline consumes ovos.entity.register (INTENT-4 §7) directly.
        """
        self.bus.emit(msg.forward("padatious:register_entity",
                                  {'file_name': file_name,
                                   "samples": samples,
                                   'name': entity_name,
                                   'lang': lang,
                                   'blacklist': blacklist or []}))

    def emit_legacy_register_template(self, msg: Message, intent_name: str,
                                       samples: List[str], lang: str,
                                       blacklisted_words: Optional[List[str]] = None,
                                       file_name: str = '',
                                       slot_blacklist: Optional[Dict[str, List[str]]] = None,
                                       requires_context: Optional[List[ContextGate]] = None,
                                       excludes_context: Optional[List[ContextGate]] = None,
                                       required_keywords: Optional[List[str]] = None,
                                       required_slots: Optional[List[str]] = None):
        """Emit the legacy ``padatious:register_intent`` topic.

        TODO: drop once the padatious pipeline consumes ovos.intent.register.template (INTENT-4 §6) directly.
        """
        self.bus.emit(msg.forward("padatious:register_intent",
                                  {'file_name': file_name,
                                   "samples": samples,
                                   'name': intent_name,
                                   'lang': lang,
                                   'blacklisted_words': blacklisted_words,
                                   'slot_blacklist': slot_blacklist or {},
                                   'required_keywords': required_keywords or [],
                                   'required_slots': required_slots or [],
                                   # OVOS-CONTEXT-1 §6/§6.1 gating
                                   # declarations, riding as unknown-field
                                   # extensions per INTENT-4 §5.3
                                   'requires_context': requires_context or [],
                                   'excludes_context': excludes_context or []}))

    # ------------------------------------------------------------------
    #  padatious bus protocol
    # ------------------------------------------------------------------

    def register_padatious_intent(self, intent_name: str, filename: str,
                                  lang: str,
                                  string_blacklist: Optional[List[str]] = None,
                                  slot_blacklist: Optional[Dict[str, List[str]]] = None,
                                  vocabs: Optional[Dict[str, List[str]]] = None):
        _legacy_warn("register_padatious_intent is deprecated, "
                     "migrate to spec-compliant template registration")
        if not isinstance(filename, str):
            raise ValueError('Filename path must be a string')
        if not exists(filename):
            raise FileNotFoundError(f'Unable to find "{filename}"')
        samples = read_resource_file(Path(filename))
        self._iface.register_template(intent_name, samples, lang, string_blacklist,
                                      file_name=filename,
                                      slot_blacklist=slot_blacklist,
                                      vocabs=vocabs)

    def register_padatious_entity(self, entity_name: str, filename: str,
                                  lang: str,
                                  blacklist: Optional[List[str]] = None):
        _legacy_warn("register_padatious_entity is deprecated, "
                     "migrate to spec-compliant entity registration")
        if not isinstance(filename, str):
            raise ValueError('Filename path must be a string')
        if not exists(filename):
            raise FileNotFoundError('Unable to find "{}"'.format(filename))
        samples = read_resource_file(Path(filename))
        self._iface.register_entity(entity_name, samples, lang,
                                    blacklisted_words=blacklist,
                                    file_name=filename)


class IntentServiceInterface:
    """OVOS-INTENT-4 / OVOS-CONTEXT-1 producer — spec registration and
    session intent-context topics (INTENT-4 §§5-8, CONTEXT-1 §5.3).

    Adapt/Padatious engine protocols live on the composed ``self._adapt`` /
    ``self._padatious`` objects; delete them when those engines are dropped.
    """

    def __init__(self, bus=None):
        self._bus = bus
        self.skill_id = self.__class__.__name__
        self.registered_intents: List[tuple] = []
        self.detached_intents: List[tuple] = []
        self._iterator_lock = RLock()
        # (vocab_type, lang) -> samples, a dict used as an ordered set:
        # membership is O(1) and the payload keeps registration order
        self._adapt_keyword_samples: Dict[tuple, Dict[str, None]] = {}
        self._adapt = _AdaptIntentApi(self)
        self._padatious = _PadatiousIntentApi(self)

    # -- bus plumbing ---------------------------------------------------

    @property
    def intent_names(self) -> List[str]:
        return [a[0] for a in self.registered_intents + self.detached_intents]

    @property
    def bus(self):
        if not self._bus:
            raise RuntimeError("bus not set. call `set_bus()` before trying to"
                               "interact with the Messagebus")
        return self._bus

    @bus.setter
    def bus(self, val):
        self.set_bus(val)

    def set_bus(self, bus=None):
        self._bus = bus or get_mycroft_bus()

    def set_id(self, skill_id: str):
        self.skill_id = skill_id

    # -- spec-compliant registration -----------------------------------

    def register_keyword(self, vocab_type: str, entity: str,
                         aliases: Optional[List[str]] = None,
                         lang: str = None):
        # OVOS-INTENT-4 §3.2: this skill is the producer of its own
        # registration, and the dug message can belong to another component.
        # Stamp a copy: later code in the same handler still reads the dug one.
        msg = dig_for_message() or Message("")
        msg = msg.forward(msg.msg_type, msg.data)
        msg.context["skill_id"] = self.skill_id
        aliases = aliases or []

        samples = self._adapt_keyword_samples.setdefault((vocab_type, lang), {})
        for value in [entity, *aliases]:
            if value:
                samples[value] = None

        # TODO: drop once _AdaptIntentApi.emit_legacy_register_vocab is removed.
        self._adapt.emit_legacy_register_vocab(msg, vocab_type, entity,
                                               aliases, lang)

    def _unmunge_vocab_name(self, vocab_type: str) -> str:
        prefix = _AdaptIntentApi.to_alnum(self.skill_id)
        if prefix and vocab_type.startswith(prefix):
            return vocab_type[len(prefix):]
        return vocab_type

    def _get_keyword_samples(self, vocab_type: str, lang: str
                             ) -> Optional[Dict[str, None]]:
        """Look up cached samples for a (possibly munged) vocab type."""
        samples = self._adapt_keyword_samples.get((vocab_type, lang))
        if samples is None:
            samples = self._adapt_keyword_samples.get(
                (self._unmunge_vocab_name(vocab_type), lang))
        return samples

    def _spec_keyword_descriptors(self, vocab_types: List[str], lang: str
                                  ) -> List[dict]:
        descriptors = []
        for vocab_type in vocab_types:
            samples = self._get_keyword_samples(vocab_type, lang)
            if not samples:
                continue
            descriptors.append({"name": self._unmunge_vocab_name(vocab_type),
                                "samples": list(samples)})
        return descriptors

    def _spec_keyword_langs(self, name: str, intent_parser: object,
                            warn: bool = False) -> Set[str]:
        """The languages an ``ovos.intent.register.keyword`` registration of
        this adapt intent goes out in: those where every vocabulary it names
        has cached samples."""
        required_names = [r[0] for r in intent_parser.requires]
        optional_names = [o[0] for o in intent_parser.optional]
        one_of_groups = [list(g) for g in intent_parser.at_least_one]
        excluded_names = list(intent_parser.excludes)

        all_names = required_names + optional_names + excluded_names + \
            [n for group in one_of_groups for n in group]
        referenced = set(all_names)
        referenced |= {self._unmunge_vocab_name(vt) for vt in all_names}
        carried: Set[str] = set()
        langs = {l for (cvt, l) in self._adapt_keyword_samples
                 if cvt in referenced}
        if not langs:
            if warn:
                LOG.debug(f"no cached adapt vocab samples for intent {name}; "
                          f"skipping {SpecMessage.INTENT_REGISTER_KEYWORD} emit")
            return carried

        for lang in langs:
            # A vocabulary with no cached samples (for example a context
            # keyword, OVOS-CONTEXT-1) cannot be described in the INTENT-4
            # payload, and a payload without it registers a weaker intent
            # than the skill declared. Skip the emit: the legacy registration
            # carries the full definition.
            missing = self._unsampled_vocab(all_names, lang)
            if missing:
                if warn:
                    LOG.warning(
                        f"not emitting {SpecMessage.INTENT_REGISTER_KEYWORD} for "
                        f"intent {name} (lang={lang}): no vocabulary samples for "
                        f"{sorted(missing)}; emitting would register the intent "
                        f"without those constraints")
                continue
            carried.add(lang)
        return carried

    def _emit_spec_keyword_intent(self, msg: Message, name: str,
                                  intent_parser: object,
                                  requires_context: Optional[List[ContextGate]] = None,
                                  excludes_context: Optional[List[ContextGate]] = None):
        required_names = [r[0] for r in intent_parser.requires]
        optional_names = [o[0] for o in intent_parser.optional]
        one_of_groups = [list(g) for g in intent_parser.at_least_one]
        excluded_names = list(intent_parser.excludes)

        intent_name = name.split(":")[-1] if name else name
        for lang in self._spec_keyword_langs(name, intent_parser, warn=True):
            payload = {
                "skill_id": self.skill_id,
                "intent_name": intent_name,
                "lang": lang,
                "required": self._spec_keyword_descriptors(required_names, lang),
                "optional": self._spec_keyword_descriptors(optional_names, lang),
                "one_of": [self._spec_keyword_descriptors(group, lang)
                           for group in one_of_groups],
                "excluded": self._spec_keyword_descriptors(excluded_names, lang),
                # OVOS-CONTEXT-1 §6/§6.1 gating declarations, riding as
                # unknown-field extensions per INTENT-4 §5.3. Not
                # vocab-bound, so unlike required/optional/excluded they
                # are not subject to the missing-sample skip above.
                "requires_context": requires_context or [],
                "excludes_context": excludes_context or [],
            }
            payload["one_of"] = [g for g in payload["one_of"] if g]
            self.bus.emit(msg.forward(SpecMessage.INTENT_REGISTER_KEYWORD,
                                      payload))

    def _unsampled_vocab(self, vocab_types: List[str], lang: str) -> List[str]:
        """Names among ``vocab_types`` with no registered samples for ``lang``."""
        return [vt for vt in vocab_types
                if not self._get_keyword_samples(vt, lang)]

    def register_intent(self, name: str, intent_parser: object,
                        requires_context: Optional[List[ContextGate]] = None,
                        excludes_context: Optional[List[ContextGate]] = None):
        # OVOS-INTENT-4 §3.2: this skill is the producer of its own
        # registration, and the dug message can belong to another component.
        # Stamp a copy: later code in the same handler still reads the dug one.
        msg = dig_for_message() or Message("")
        msg = msg.forward(msg.msg_type, msg.data)
        msg.context["skill_id"] = self.skill_id
        # INTENT-4 §8.1: replace any prior registration under this name.
        slot = None
        for i, (registered_name, _) in enumerate(self.registered_intents):
            if registered_name == name:
                slot = i
                break
        if slot is not None and self.registered_intents[slot] == (name, intent_parser):
            return
        self._adapt.emit_legacy_register_intent(
            msg, intent_parser,
            requires_context=requires_context,
            excludes_context=excludes_context)
        self._emit_spec_keyword_intent(msg, name, intent_parser,
                                       requires_context=requires_context,
                                       excludes_context=excludes_context)
        if slot is None:
            self.registered_intents.append((name, intent_parser))
        else:
            self.registered_intents[slot] = (name, intent_parser)
        self.detached_intents = [detached for detached in self.detached_intents
                                 if detached[0] != name]

    @staticmethod
    def _clean_padatious_name(name: str) -> str:
        """Strip the ``<skill_id>:`` prefix, a trailing ``.intent`` suffix
        and a trailing ``_<md5>`` hash munge (``register_entity_file``
        internal naming).

        Current ``register_intent_file`` already passes a canonical name, so
        the suffix strip only fires for a caller that still uses the legacy
        spelling (the deprecated ``register_padatious_intent`` API)."""
        name = name.split(':')[-1]
        if name.endswith(INTENT_FILE_SUFFIX):
            name = name[:-len(INTENT_FILE_SUFFIX)]
        name = re.sub(r'_[0-9a-f]{32}$', '', name)
        return name

    def register_entity(self, entity_name: str, samples: List[str],
                        lang: str,
                        blacklisted_words: Optional[List[str]] = None,
                        file_name: str = ''):
        # INTENT-4 §7.2: skip empty/non-string/malformed entries, don't abort.
        samples = [s for s in samples or [] if isinstance(s, str) and s.strip()]
        samples = _drop_malformed_samples(samples, entity_name, lang,
                                          self.skill_id)
        if not samples:
            LOG.warning(f"{self.skill_id}: not registering entity "
                        f"'{entity_name}' ({lang}), it has no valid samples")
            return
        # OVOS-INTENT-4 §3.2: this skill is the producer of its own
        # registration, and the dug message can belong to another component.
        # Stamp a copy: later code in the same handler still reads the dug one.
        msg = dig_for_message() or Message("")
        msg = msg.forward(msg.msg_type, msg.data)
        msg.context["skill_id"] = self.skill_id
        # TODO: drop once _PadatiousIntentApi.emit_legacy_register_entity is removed.
        self._padatious.emit_legacy_register_entity(msg, entity_name, samples,
                                                     lang, file_name,
                                                     blacklist=blacklisted_words)
        self.bus.emit(msg.forward(SpecMessage.ENTITY_REGISTER,
                                  {"skill_id": self.skill_id,
                                   "entity_name": self._clean_padatious_name(entity_name),
                                   "lang": lang,
                                   "samples": samples}))

    def register_template(self, intent_name: str, samples: List[str],
                          lang: str,
                          blacklisted_words: Optional[List[str]] = None,
                          file_name: str = '',
                          slot_blacklist: Optional[Dict[str, List[str]]] = None,
                          vocabs: Optional[Dict[str, List[str]]] = None,
                          requires_context: Optional[List[ContextGate]] = None,
                          excludes_context: Optional[List[ContextGate]] = None,
                          required_keywords: Optional[List[str]] = None,
                          required_slots: Optional[List[str]] = None):
        required_slots = check_required_slots(required_slots)
        # INTENT-4 §6.3: skip empty and non-string entries, don't abort.
        samples = [s for s in samples or [] if isinstance(s, str) and s.strip()]
        if not samples:
            LOG.warning(f"{self.skill_id}: not registering template "
                        f"'{intent_name}' ({lang}), it has no valid samples")
            return
        # OVOS-INTENT-4 §6.1: the payload's `slots` are bare names and the
        # `slot_types` map declares each one's type, so the type prefix an
        # author wrote (OVOS-INTENT-1 §3.4) is read off the templates and then
        # folded away — §4.1 expansion emits bare `{name}`, and an engine that
        # does not implement typed slots sees exactly an untyped template.
        slot_types = declared_slot_types(samples)
        samples = [strip_type_prefixes(sample) for sample in samples]
        # OVOS-INTENT-1 §3.6/§3.7: validate with <name> refs held by a placeholder.
        samples = _drop_malformed_samples(samples, intent_name, lang,
                                          self.skill_id)
        if vocabs:
            # OVOS-INTENT-1 §3.7/§4.3/§6.3: inline <name> refs, dropping oversized/cyclic ones.
            inlined = []
            for sample in samples:
                try:
                    inlined.append(inline_keywords(
                        sample, vocabs,
                        max_values=_MAX_INLINE_VOCAB_VALUES))
                except MalformedTemplate as err:
                    LOG.warning(f"Skipping template line in '{intent_name}' "
                                f"(skill_id={self.skill_id}, lang={lang}): "
                                f"{sample!r} ({err})")
            samples = inlined
        if not samples:
            LOG.warning(f"{self.skill_id}: not registering template "
                        f"'{intent_name}' ({lang}), it has no valid samples")
            return
        # INTENT-3 §5.3 / INTENT-4 §6.3: a required slot that no valid
        # template of this language declares can never be extracted, so the
        # registration is malformed. Other languages register independently.
        available = declared_slots(samples)
        missing = [slot for slot in required_slots if slot not in available]
        if missing:
            LOG.warning(f"{self.skill_id}: not registering template "
                        f"'{intent_name}' ({lang}), no template declares "
                        f"required slot(s) {missing}")
            return
        name = self._clean_padatious_name(intent_name)
        data = {'file_name': file_name,
                "samples": samples,
                'name': intent_name,
                'lang': lang,
                'blacklisted_words': blacklisted_words,
                'required_keywords': required_keywords or [],
                'required_slots': required_slots,
                # kept so a skill can resolve a slot's declared type when it
                # reads OVOS-INTENT-1 §5.6 entries off a dispatch message
                'slot_types': slot_types}
        # INTENT-4 §8.1: replace any prior registration of this (intent_name, lang).
        slot = None
        for i, (registered_name, registered_data) in enumerate(self.registered_intents):
            if (registered_name == name and isinstance(registered_data, dict)
                    and registered_data.get('lang') == lang):
                slot = i
                break
        if slot is not None and self.registered_intents[slot][1] == data:
            return
        # OVOS-INTENT-4 §3.2: this skill is the producer of its own
        # registration, and the dug message can belong to another component.
        # Stamp a copy: later code in the same handler still reads the dug one.
        msg = dig_for_message() or Message("")
        msg = msg.forward(msg.msg_type, msg.data)
        msg.context["skill_id"] = self.skill_id
        # TODO: drop once _PadatiousIntentApi.emit_legacy_register_template is removed.
        self._padatious.emit_legacy_register_template(msg, intent_name, samples,
                                                       lang, blacklisted_words,
                                                       file_name,
                                                       slot_blacklist=slot_blacklist,
                                                       requires_context=requires_context,
                                                       excludes_context=excludes_context,
                                                       required_keywords=required_keywords,
                                                       required_slots=required_slots)
        self.bus.emit(msg.forward(SpecMessage.INTENT_REGISTER_TEMPLATE,
                                  {"skill_id": self.skill_id,
                                   "intent_name": self._clean_padatious_name(intent_name),
                                   "lang": lang,
                                   "samples": samples,
                                   "blacklist": blacklisted_words or [],
                                   "slot_blacklist": slot_blacklist or {},
                                   "required_keywords": required_keywords or [],
                                   "required_slots": required_slots,
                                   # OVOS-CONTEXT-1 §6/§6.1 gating
                                   # declarations, riding as unknown-field
                                   # extensions per INTENT-4 §5.3
                                   "requires_context": requires_context or [],
                                   "excludes_context": excludes_context or [],
                                   **({"slot_types": slot_types} if slot_types else {})}))
        if slot is None:
            self.registered_intents.append((name, data))
        else:
            self.registered_intents[slot] = (name, data)
        # as in register_intent: a re-registered template is not detached
        self.detached_intents = [detached for detached in self.detached_intents
                                 if detached[0] != name]

    # -- lifecycle ------------------------------------------------------

    def remove_intent(self, intent_name: str):
        msg = dig_for_message() or Message("")
        # registered_intents/detached_intents are keyed by the bare canonical
        # name; callers may pass it bare, "<skill_id>:"-prefixed or with the
        # ".intent" suffix
        key = self._clean_padatious_name(intent_name)
        if key in self.intent_names:
            LOG.info(f"Detaching intent: {key}")
            self.detached_intents.append((key, self.get_intent(key)))
            self.registered_intents = [pair for pair in self.registered_intents
                                       if pair[0] != key]
        # OVOS-INTENT-4 §3.2: the payload skill_id must equal
        # context.skill_id. The dug message can belong to another component,
        # so stamp the forward, never the dug message.
        out = msg.forward(SpecMessage.INTENT_DEREGISTER,
                          {"skill_id": self.skill_id,
                           "intent_name": intent_name})
        out.context["skill_id"] = self.skill_id
        self.bus.emit(out)

    def intent_is_detached(self, intent_name: str) -> bool:
        key = self._clean_padatious_name(intent_name)
        with self._iterator_lock:
            return any(name == key for name, _ in self.detached_intents)

    def detach_all(self):
        for name in self.intent_names:
            self.remove_intent(name)
        if self.registered_intents:
            LOG.error(f"Expected an empty list; got: {self.registered_intents}")
            self.registered_intents = []
        self.detached_intents = []

    def get_intent(self, intent_name: str) -> Optional[object]:
        key = self._clean_padatious_name(intent_name)
        with self._iterator_lock:
            for intents in (self.registered_intents, self.detached_intents):
                for name, intent in intents:
                    if name == key and intent is not None:
                        return intent
        return None

    def __iter__(self):
        return iter(self.registered_intents)

    def __contains__(self, val):
        return any(i[0] == val for i in self.registered_intents)

    # -- backward-compat facade: thin delegates to self._adapt/self._padatious --

    def register_adapt_keyword(self, vocab_type: str, entity: str,
                               aliases: Optional[List[str]] = None,
                               lang: str = None):
        _legacy_warn("IntentServiceInterface.register_adapt_keyword is "
                     "deprecated; migrate to spec-compliant keyword "
                     "registration (register_keyword)")
        return self._adapt.register_adapt_keyword(vocab_type, entity, aliases, lang)

    def register_adapt_regex(self, regex: str, lang: str = None):
        _legacy_warn("IntentServiceInterface.register_adapt_regex is "
                     "deprecated; regex intents are adapt-engine only and "
                     f"will be removed with the adapt engine in {_DEPRECATION_VERSION}")
        return self._adapt.register_adapt_regex(regex, lang)

    def register_adapt_intent(self, name: str, intent_parser: object):
        _legacy_warn("IntentServiceInterface.register_adapt_intent is "
                     "deprecated; migrate to spec-compliant intent "
                     "registration (register_intent)")
        return self._adapt.register_adapt_intent(name, intent_parser)

    def _set_context(self, context: str, word: str, origin: str,
                      original_key: Optional[str] = None,
                      turns_remaining: Optional[int] = None,
                      expires_at: Optional[float] = None,
                      decay: bool = True,
                      message: Optional[Message] = None):
        """Non-warning implementation shared by the deprecated public facade
        (`set_context`) and OVOSSkill's own supported `set_context`/
        `remove_context` API (ovos_workshop/skills/ovos.py), which delegates
        here so the SUPPORTED base-class path does not itself trigger the
        facade's external-caller deprecation warning."""
        return self._adapt.set_context(context, word, origin,
                                        original_key=original_key,
                                        turns_remaining=turns_remaining,
                                        expires_at=expires_at,
                                        decay=decay, message=message)

    def set_context(self, context: str, word: str, origin: str,
                     original_key: Optional[str] = None):
        _legacy_warn("IntentServiceInterface.set_context is deprecated; "
                     "adapt-engine context is engine-specific")
        return self._set_context(context, word, origin,
                                  original_key=original_key)

    def _remove_context(self, context: str, original_key: Optional[str] = None):
        """Non-warning implementation shared by the deprecated public facade
        (`remove_context`) and OVOSSkill's own supported `remove_context`."""
        return self._adapt.remove_context(context, original_key=original_key)

    def remove_context(self, context: str, original_key: Optional[str] = None):
        _legacy_warn("IntentServiceInterface.remove_context is deprecated; "
                     "adapt-engine context is engine-specific")
        return self._remove_context(context, original_key=original_key)

    def set_adapt_context(self, context: str, word: str, origin: str):
        _legacy_warn("IntentServiceInterface.set_adapt_context is "
                     "deprecated; adapt-engine context is engine-specific")
        return self._adapt.set_adapt_context(context, word, origin)

    def remove_adapt_context(self, context: str):
        _legacy_warn("IntentServiceInterface.remove_adapt_context is "
                     "deprecated; adapt-engine context is engine-specific")
        return self._adapt.remove_adapt_context(context)

    def detach_intent(self, intent_name: str):
        _legacy_warn("IntentServiceInterface.detach_intent is deprecated; "
                     "migrate to spec-compliant deregistration")
        return self._adapt.detach_intent(intent_name)

    def get_intent_names(self):
        _legacy_warn("IntentServiceInterface.get_intent_names is deprecated")
        return self._adapt.get_intent_names()

    def register_padatious_intent(self, intent_name: str, filename: str,
                                  lang: str,
                                  string_blacklist: Optional[List[str]] = None,
                                  slot_blacklist: Optional[Dict[str, List[str]]] = None,
                                  vocabs: Optional[Dict[str, List[str]]] = None):
        _legacy_warn("IntentServiceInterface.register_padatious_intent is "
                     "deprecated; migrate to spec-compliant template "
                     "registration (register_template)")
        return self._padatious.register_padatious_intent(
            intent_name, filename, lang, string_blacklist, slot_blacklist,
            vocabs=vocabs)

    def register_padatious_entity(self, entity_name: str, filename: str,
                                  lang: str,
                                  blacklist: Optional[List[str]] = None):
        _legacy_warn("IntentServiceInterface.register_padatious_entity is "
                     "deprecated; migrate to spec-compliant entity registration")
        return self._padatious.register_padatious_entity(entity_name, filename,
                                                         lang, blacklist)


# -- backward-compat module-level aliases --
to_alnum = _AdaptIntentApi.to_alnum
munge_regex = _AdaptIntentApi.munge_regex
munge_intent_parser = _AdaptIntentApi.munge_intent_parser
