"""Intent layers gated by intent context.

An "intent layer" is a named group of intents that should only be matchable
while the layer is active. Instead of mutating the global enabled/disabled
intent set (detaching/re-attaching intents from the intent service), each layer
is mapped to a synthetic **intent context** token. Every intent belonging to a
layer additionally *requires* that context token, so adapt only validates it
while the context is set on the session.

- activating a layer  -> `skill.set_context(<layer token>)`
- deactivating a layer -> `skill.remove_context(<layer token>)`

The intents themselves stay registered for the lifetime of the skill; what
changes is whether their required context is present. This keeps the intent
service stable (no detach/attach churn) and makes layer gating per-session,
matching how the rest of OVOS contextual intents behave.
"""
import sys
from functools import wraps
from typing import Optional, List

from ovos_bus_client import MessageBusClient
from ovos_bus_client.message import Message, dig_for_message
from ovos_bus_client.session import SessionManager
from ovos_utils.log import LOG


def layer_context_token(layer_name: str) -> str:
    """The intent-context keyword that gates a layer.

    It has no skill_id prefix: `set_context` and the adapt intent munging
    both add the alphanumeric skill_id.
    @param layer_name: bare layer name (without skill_id prefix)
    """
    return f"layer_{layer_name}"


def dig_for_skill(max_records: int = 10) -> Optional[object]:
    """
    Dig through the call stack to locate a Skill object
    @param max_records: maximum number of caller frames to check
    @return: Skill or AbstractApplication instance if found
    """

    from ovos_workshop.skills.ovos import OVOSSkill

    frame = sys._getframe(1)
    for _ in range(max_records):
        if frame is None:
            break
        local_vars = frame.f_locals
        if local_vars.get("self"):
            obj = local_vars["self"]
            if isinstance(obj, OVOSSkill):
                return obj
        elif local_vars.get("args"):
            for obj in local_vars["args"]:
                if isinstance(obj, OVOSSkill):
                    return obj
        frame = frame.f_back
    return None


def _bound_layers(skill: object) -> "IntentLayers":
    skill.intent_layers = skill.intent_layers or IntentLayers().bind(skill)
    return skill.intent_layers


def enables_layer(layer_name: str):
    """
    Decorator to activate an intent layer (set its context) after the
    decorated method runs.
    @param layer_name: name of intent layer to activate
    """
    def layer_handler(func):
        @wraps(func)
        def call_function(*args, **kwargs):
            skill = dig_for_skill()
            layers = _bound_layers(skill)
            func(*args, **kwargs)
            layers.activate_layer(layer_name)

        return call_function

    return layer_handler


def disables_layer(layer_name: str):
    """
    Decorator to deactivate an intent layer (remove its context) after the
    decorated method runs.
    @param layer_name: name of intent layer to deactivate
    """
    def layer_handler(func):
        @wraps(func)
        def call_function(*args, **kwargs):
            skill = dig_for_skill()
            layers = _bound_layers(skill)
            func(*args, **kwargs)
            layers.deactivate_layer(layer_name)

        return call_function

    return layer_handler


def replaces_layer(layer_name: str, intent_list: Optional[List[str]]):
    """
    Replaces intents at the specified layer
    @param layer_name: name of intent layer to replace
    @param intent_list: list of new intents for the specified layer
    """
    def layer_handler(func):
        @wraps(func)
        def call_function(*args, **kwargs):
            skill = dig_for_skill()
            layers = _bound_layers(skill)
            func(*args, **kwargs)
            layers.replace_layer(layer_name, intent_list)

        return call_function

    return layer_handler


def removes_layer(layer_name: str):
    """
    Decorator to remove an intent layer (forget it and drop its context) after
    the decorated method runs.
    @param layer_name: name of intent layer to remove
    """
    def layer_handler(func):
        @wraps(func)
        def call_function(*args, **kwargs):
            skill = dig_for_skill()
            layers = _bound_layers(skill)
            func(*args, **kwargs)
            layers.remove_layer(layer_name)

        return call_function

    return layer_handler


def resets_layers():
    """
    Decorator to reset intent layers (deactivate all layer contexts)
    """
    def layer_handler(func):
        @wraps(func)
        def call_function(*args, **kwargs):
            skill = dig_for_skill()
            layers = _bound_layers(skill)
            func(*args, **kwargs)
            layers.reset()

        return call_function

    return layer_handler


def layer_intent(intent_parser: callable, layer_name: str):
    """
    Decorator for adding a method as an intent handler belonging to an
    intent layer.

    The intent is augmented to *require* the layer's context token, so it can
    only match while the layer is active. For adapt intents (IntentBuilder /
    Intent) the requirement is injected directly; for padatious `.intent` files
    the gating is enforced at registration time via `register_intent_layer`.

    @param intent_parser: intent parser method
    @param layer_name: name of intent layer intent is associated with
    """

    def real_decorator(func):
        nonlocal intent_parser
        if not hasattr(func, 'intents'):
            func.intents = []
        if not hasattr(func, 'intent_layers'):
            func.intent_layers = {}

        token = layer_context_token(layer_name)

        if hasattr(intent_parser, "require"):  # IntentBuilder
            intent_parser = intent_parser.require(token)

        func.intents.append(intent_parser)
        if layer_name not in func.intent_layers:
            func.intent_layers[layer_name] = []

        if hasattr(intent_parser, "build"):
            intent = intent_parser.build()
            intent_name = intent.name or func.__name__
        elif hasattr(intent_parser, "name"):
            intent_name = intent_parser.name
        else:
            intent_name = intent_parser

        func.intent_layers[layer_name].append(intent_name)
        return func

    return real_decorator


# a skill can call a layer method from deep in its own code, and the default
# of dig_for_message (10 frames) does not reach the handler from there
_MESSAGE_SEARCH_DEPTH = 50


class IntentLayers:
    """Manage intent layers via intent context.

    Each layer maps to a single context token. Activating a layer sets that
    context on the intent service; deactivating removes it. The layer's intents
    require the token (see `layer_intent`), so they only match while active.
    """

    def __init__(self):
        self._skill = None
        # layer_name (skill-id-prefixed) -> list of intent names (informational)
        self._layers = {}

    def bind(self, skill: object):
        if skill:
            self._skill = skill
        return self

    @property
    def skill(self):
        return self._skill

    @property
    def bus(self) -> Optional[MessageBusClient]:
        return self._skill.bus if self._skill else None

    @property
    def skill_id(self) -> str:
        return self._skill.skill_id if self._skill else "IntentLayers"

    @property
    def active_layers(self) -> List[str]:
        """The layers that are active in the session of the current message,
        or in the default session when there is no message.

        Each read gives a new list, so a change to it has no effect: use
        `activate_layer` and `deactivate_layer`.
        """
        return [layer for layer in self._layers if self.is_active(layer)]

    def _full_name(self, layer_name: str) -> str:
        if not layer_name.startswith(f"{self.skill_id}:"):
            layer_name = f"{self.skill_id}:{layer_name}"
        return layer_name

    @staticmethod
    def _bare_name(full_name: str) -> str:
        return full_name.split(":")[-1]

    def update_layer(self, layer_name: str,
                     intent_list: Optional[List[str]] = None):
        """Register intents under a (possibly new) layer."""
        layer_name = self._full_name(layer_name)
        intent_list = intent_list or []
        if layer_name not in self._layers:
            self._layers[layer_name] = []
        self._layers[layer_name] += intent_list
        LOG.info(f"Adding {intent_list} to {layer_name}")

    def _message_to_write(self, layer_name: str,
                          message: Optional[Message]) -> Optional[Message]:
        """The message whose session a layer change goes to."""
        message = message or dig_for_message(max_records=_MESSAGE_SEARCH_DEPTH)
        # before the skill is ready (initialize) there is no message to find
        if message is None and self.skill and self.skill.status.check_ready():
            LOG.warning(f"no message found for layer '{layer_name}', so the "
                        "default session changes: pass `message` to the layer "
                        "method")
        return message

    def activate_layer(self, layer_name: str,
                       message: Optional[Message] = None):
        """Activate a layer by setting its intent context.

        The session is the one of `message`, or of the message being handled.
        """
        layer_name = self._full_name(layer_name)
        if layer_name in self._layers:
            LOG.info("activating layer named: " + layer_name)
            # `set_context` takes the message from this frame
            message = self._message_to_write(layer_name, message)
            if self.skill:
                token = layer_context_token(self._bare_name(layer_name))
                # the word is the token itself so adapt has a value to inject
                self.skill.set_context(token, token)
        else:
            LOG.debug("no layer named: " + layer_name)

    def deactivate_layer(self, layer_name: str,
                         message: Optional[Message] = None):
        """Deactivate a layer by removing its intent context."""
        layer_name = self._full_name(layer_name)
        if layer_name in self._layers:
            LOG.info("deactivating layer named: " + layer_name)
            message = self._message_to_write(layer_name, message)
            if self.skill:
                self.skill.remove_context(
                    layer_context_token(self._bare_name(layer_name)))
        else:
            LOG.debug("no layer named: " + layer_name)

    def remove_layer(self, layer_name: str,
                     message: Optional[Message] = None):
        """Forget a layer entirely (deactivating it first)."""
        layer_name = self._full_name(layer_name)
        if layer_name in self._layers:
            self.deactivate_layer(layer_name, message)
            LOG.info("removing layer named: " + layer_name)
            self._layers.pop(layer_name)
        else:
            LOG.debug("no layer named: " + layer_name)

    def replace_layer(self, layer_name: str,
                      intent_list: Optional[List[str]] = None):
        """Replace the intent names tracked for a layer."""
        layer_name = self._full_name(layer_name)
        if layer_name in self._layers:
            LOG.info("replacing layer named: " + layer_name)
            self._layers[layer_name] = intent_list or []
        else:
            self.update_layer(layer_name, intent_list)

    def reset(self, message: Optional[Message] = None):
        """Deactivate every layer (remove all layer contexts)."""
        LOG.info("Resetting layers")
        # every known layer: `active_layers` is one list for all sessions, so
        # a reset in another session may have emptied it
        for layer_name in list(self._layers):
            self.deactivate_layer(layer_name, message)

    disable = reset

    def is_active(self, layer_name: str, session=None) -> bool:
        """True if the layer is active.

        Layer gating is per-session: the context of `session` decides, or of
        the current message's session, or of the default session.
        """
        layer_name = self._full_name(layer_name)
        sess = session or SessionManager.get(
            dig_for_message(max_records=_MESSAGE_SEARCH_DEPTH))
        token = layer_context_token(self._bare_name(layer_name))
        alnum_id = self.skill.alphanumeric_skill_id if self.skill else ""
        full_token = alnum_id + token
        # `full_token` names the skill: the value of an entry is the bare
        # token, which every skill with a layer of this name shares
        return any(full_token in [d[1] for d in c.get("data", [])]
                   for c in sess.context.get_context())
