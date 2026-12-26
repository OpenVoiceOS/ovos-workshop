"""UniversalSkill with decorated intents, and messages without __tags__."""
import threading
import unittest

from ovos_bus_client import Message
from ovos_utils.fakebus import FakeBus

from ovos_workshop.decorators import intent_handler
from ovos_workshop.intents import IntentBuilder
from ovos_workshop.skills.auto_translatable import UniversalSkill


class _Translator:
    def translate(self, text, source=None, target=None):
        return f"T({text})"


class _DecoratedSkill(UniversalSkill):
    def __init__(self, *args, **kwargs):
        self.received = []
        self.done = threading.Event()
        super().__init__(*args, **kwargs)

    @intent_handler("x.intent")
    def handle_file_intent(self, message):
        self.received.append(message.data)
        self.done.set()

    @intent_handler(IntentBuilder("AdaptIntent").require("Keyword"))
    def handle_adapt_intent(self, message):
        pass


def _skill(skill_id, cls=_DecoratedSkill):
    skill = cls(bus=FakeBus(), skill_id=skill_id, internal_language="en-us")
    skill.translator = _Translator()
    return skill


class TestDecoratedIntents(unittest.TestCase):
    def test_loads_and_translates_once(self):
        skill = _skill("test.universal.decorated")
        skill.bus.emit(Message("test.universal.decorated:x",
                               {"utterance": "hola"},
                               {"lang": "es-es", "skill_id": "test.universal.decorated"}))
        self.assertTrue(skill.done.wait(5))
        self.assertEqual(skill.received, [{"utterance": "T(hola)"}])


class TestTranslateTags(unittest.TestCase):
    def test_message_without_tags(self):
        skill = _skill("test.universal.notags", UniversalSkill)
        msg = skill.translate_message(
            Message("x", {"utterance": "hola"}, {"lang": "es-es"}))
        self.assertEqual(msg.data, {"utterance": "T(hola)"})

    def test_tags_still_translated(self):
        skill = _skill("test.universal.tags", UniversalSkill)
        msg = skill.translate_message(
            Message("x", {"utterance": "hola", "__tags__": [{"key": "mundo"}]},
                    {"lang": "es-es"}))
        self.assertEqual(msg.data["__tags__"], ["T(mundo)"])
