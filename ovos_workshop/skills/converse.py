import abc
from inspect import signature
from typing import Optional

from ovos_bus_client.message import Message
from ovos_bus_client.message import dig_for_message
from ovos_bus_client.session import SessionManager
from ovos_config.config import Configuration
from ovos_spec_tools import closest_lang, standardize_lang
from ovos_utils.log import LOG
from ovos_utils.skills import get_non_properties
from padacioso import IntentContainer

from ovos_workshop.decorators.killable import AbortEvent, killable_event, AbortQuestion
from ovos_workshop.resource_files import ResourceFile
from ovos_workshop.skills.ovos import OVOSSkill


class ConversationalSkill(OVOSSkill):
    def __init__(self, *args, **kwargs):
        self.converse_matchers = {}
        self._converse_handler = None
        super().__init__(*args, **kwargs)

    def activate(self, duration_minutes=None):
        """
        Mark this skill as active and push to the top of the active skills list.
        This enables converse method to be called even without skill being
        used in last 5 minutes.

        :param duration_minutes: duration in minutes for skill to remain active
         (-1 for infinite)
        """
        if duration_minutes is None:
            duration_minutes = Configuration().get("skills", {}).get("converse", {}).get("timeout", 300) / 60  # convert to minutes

        msg = dig_for_message() or Message("")
        if "skill_id" not in msg.context:
            msg.context["skill_id"] = self.skill_id

        m1 = msg.forward("intent.service.skills.activate",
                         data={"skill_id": self.skill_id,
                               "timeout": duration_minutes})
        self.bus.emit(m1)

    def deactivate(self):
        """
        Mark this skill as inactive and remove from the active skills list.
        This stops converse method from being called.
        """
        msg = dig_for_message() or Message("")
        if "skill_id" not in msg.context:
            msg.context["skill_id"] = self.skill_id
        self.bus.emit(msg.forward("intent.service.skills.deactivate",
                                  data={"skill_id": self.skill_id}))

    def _register_system_event_handlers(self):
        super()._register_system_event_handlers()
        # OVOS-CONVERSE-1 §6.2 broadcast poll: one static topic for every
        # candidate, membership decided by session.converse_handlers
        self.add_event("ovos.converse.ping", self._handle_converse_broadcast_ack, speak_errors=False)
        # V0 compat: pre-broadcast cores still address each candidate by topic
        self.add_event(f"{self.skill_id}.converse.ping", self._handle_converse_ack, speak_errors=False)
        self.add_event(f"{self.skill_id}.converse.request", self._handle_converse_request, speak_errors=False)
        self.add_event(f"{self.skill_id}.activate", self.handle_activate, speak_errors=False)
        self.add_event(f"{self.skill_id}.deactivate", self.handle_deactivate, speak_errors=False)
        self.add_event("intent.service.skills.deactivated", self._handle_skill_deactivated, speak_errors=False)
        self.add_event("intent.service.skills.activated", self._handle_skill_activated, speak_errors=False)

    def _register_decorated(self):
        """
        Register the methods decorated with `conversational_intent`.
        Properties are skipped: getattr on a property runs its code.
        """
        super()._register_decorated()
        for attr_name in get_non_properties(self):
            method = getattr(self, attr_name)
            if hasattr(method, 'converse'):
                self._register_converse_handler(method)
            for intent_file in getattr(method, 'converse_intents', []):
                self.register_converse_intent(intent_file, method)

    def _register_converse_handler(self, method):
        """Make a `converse_handler` method this skill's `converse`."""
        if method == self._converse_handler:
            return
        if self._converse_handler:
            self.log.error(f"{self.skill_id} has the converse handler "
                           f"'{self._converse_handler.__name__}'; ignoring "
                           f"'{method.__name__}': a skill has one converse handler")
            return
        self._converse_handler = method
        self.converse = method

    def register_converse_intent(self, intent_file, handler):
        """ converse padacioso intents """
        name = f'{self.skill_id}.converse:{intent_file}'
        fuzzy = not self.settings.get("strict_intents", False)

        for lang in self.native_langs:
            if lang not in self.converse_matchers:
                self.converse_matchers[lang] = IntentContainer(fuzz=fuzzy)

            resources = self.load_lang(self.res_dir, lang)
            resource_file = ResourceFile(resources.types.intent, intent_file)
            if resource_file.file_path is None:
                self.log.error(f'Unable to find "{intent_file}"')
                continue
            filename = str(resource_file.file_path)

            with open(filename) as f:
                samples = [l.strip() for l in f.read().split("\n")
                           if l and not l.startswith("#")]

            self.converse_matchers[lang].add_intent(name, samples)

        self.add_event(name, handler, 'mycroft.skill.handler')

    def _get_closest_lang(self, lang: str) -> Optional[str]:
        if self.converse_matchers:
            lang = standardize_lang(lang)
            return closest_lang(lang, list(self.converse_matchers.keys()))
        return None

    def _handle_converse_ack(self, message: Message):
        """
        Inform skills service if we want to handle converse. Individual skills
        must implement self.can_converse
        @param message: `{self.skill_id}.converse.ping` Message
        """
        try:
            can_handle = self.can_converse(message)
        except NotImplementedError:  # the skill does not take part in converse
            can_handle = False
        self.bus.emit(message.reply(
            "skill.converse.pong",
            data={"skill_id": self.skill_id,
                  "can_handle": can_handle},
            context={"skill_id": self.skill_id}))

    def _handle_converse_broadcast_ack(self, message: Message):
        """
        Answer the OVOS-CONVERSE-1 §4.2 broadcast poll.

        The ping names no candidate. Per §9.3 this skill answers only when
        its skill_id is in `session.converse_handlers`, which is distinct
        from `session.active_handlers` (§2.1).
        @param message: `ovos.converse.ping` Message
        """
        session = SessionManager.get(message)
        if not any(h.get("skill_id") == self.skill_id
                   for h in session.converse_handlers):
            return  # not a candidate this round

        try:
            result = self.can_converse(message)
        except NotImplementedError:  # the skill does not take part in converse
            result = False
        self.bus.emit(message.reply(
            "ovos.converse.pong",
            data={"skill_id": self.skill_id,
                  "result": result},
            context={"skill_id": self.skill_id}))

    def _handle_skill_activated(self, message: Message):
        """
        Intent service activated a skill. If it was this skill,
        emit a skill activation message.
        @param message: `intent.service.skills.activated` Message
        """
        if message.data.get("skill_id") == self.skill_id:
            self.bus.emit(message.forward(f"{self.skill_id}.activate"))

    def _handle_skill_deactivated(self, message):
        """
        Intent service deactivated a skill. If it was this skill,
        emit a skill deactivation message.
        @param message: `intent.service.skills.deactivated` Message
        """
        if message.data.get("skill_id") == self.skill_id:
            self.bus.emit(message.forward(f"{self.skill_id}.deactivate"))

    def _on_timeout(self):
        """_handle_converse_request timed out and was forcefully killed by ovos-core"""
        message = dig_for_message()
        self.bus.emit(message.forward(
            f"{self.skill_id}.converse.killed",
            data={"error": "timed out"}))

    @killable_event("ovos.skills.converse.force_timeout",
                    callback=_on_timeout, check_skill_id=True)
    def _handle_converse_request(self, message: Message):
        """
        If this skill is requested and supports converse, handle the user input
        with `converse`.
        @param message: `{self.skill_id}.converse.request` Message
        """
        # swap source/destination in context (ensure skill emitted messages have correct routing)
        message = message.reply(message.msg_type, message.data)
        response_message = message.forward('skill.converse.response',
                                    {"skill_id": self.skill_id, "result": False})

        # check if a conversational intent triggered
        # these are skill specific intents that may trigger instead of converse
        if self._handle_converse_intents(message):
            response_message.data["result"] = True
        else:
            try:
                # converse can have multiple signatures
                params = signature(self.converse).parameters
                kwargs = {"message": message,
                          "utterances": message.data['utterances'],
                          "lang": standardize_lang(message.data['lang'])}
                kwargs = {k: v for k, v in kwargs.items() if k in params}

                response_message.data["result"] = self.converse(**kwargs)
            except (AbortQuestion, AbortEvent):
                response_message.data["error"] = "killed"
            except Exception as e:
                LOG.error(e)
                response_message.data["error"] =  repr(e)

        self.bus.emit(response_message)
        # PIPELINE-1 §9.5: the core emits `ovos.utterance.handled` for a
        # converse match itself; the skill must not also emit it.

    def _handle_converse_intents(self, message):
        """ called before converse method
        this gives active skills a chance to parse their own intents and
        consume the utterance, see conversational_intent decorator for usage
        """
        lang = self._get_closest_lang(self.lang)
        if lang is None:  # no intents registered for this lang
            return None

        best_score = 0
        response = None

        for utt in message.data['utterances']:
            match = self.converse_matchers[lang].calc_intent(utt)
            if match.get("conf", 0) > best_score:
                best_score = match["conf"]
                response = message.forward(match["name"], match["entities"])

        if not response or best_score < self.settings.get("min_intent_conf", 0.5):
            return False

        # send intent event
        self.bus.emit(response)
        return True

    @abc.abstractmethod
    def can_converse(self, message: Message) -> bool:
        """
        Override to say whether this skill can handle the utterance during
        the converse phase.

        The transcriptions are in `message.data["utterances"]`, and
        `SessionManager.get(message)` gives the session (for the language).
        """
        raise NotImplementedError

    @abc.abstractmethod
    def converse(self, message: Message):
        """
        Handle the user's utterance. Called only after `can_converse`
        returned True and this skill was chosen.
        """
        raise NotImplementedError

    def handle_activate(self, message: Message):
        """
        Called when this skill is considered active by the intent service;
        converse method will be called with every utterance.
        Override this method to do any optional preparation.
        @param message: `{self.skill_id}.activate` Message
        """

    def handle_deactivate(self, message: Message):
        """
        Called when this skill is no longer considered active by the intent
        service; converse method will not be called until skill is active again.
        Override this method to do any optional cleanup.
        @param message: `{self.skill_id}.deactivate` Message
        """
