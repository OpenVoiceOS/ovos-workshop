"""IntentLayers.reset removes the layer of the session that resets."""
import unittest

from ovos_bus_client import Message
from ovos_bus_client.session import Session, SessionManager
from ovos_utils.fakebus import FakeBus

from ovos_workshop.decorators import layer_intent
from ovos_workshop.intents import IntentBuilder
from ovos_workshop.skills.ovos import OVOSSkill


class Quiz(OVOSSkill):
    def initialize(self):
        self.add_event("quiz.ask", self.handle_ask)
        self.add_event("quiz.reset", self.handle_reset)

    @layer_intent(IntentBuilder("yes").require("YesKeyword"), "question")
    def handle_yes(self, message):
        pass

    def handle_ask(self, message):
        self.intent_layers.activate_layer("question")

    def handle_reset(self, message):
        self.intent_layers.reset()


class TestLayerResetPerSession(unittest.TestCase):
    def test_a_reset_in_each_session_removes_its_layer(self):
        bus = FakeBus()
        skill = Quiz(skill_id="quiz.test", bus=bus)
        self.addCleanup(skill.default_shutdown)

        def emit(topic, session):
            message = Message(topic, context={"session": session.serialize()})
            bus.emit(message)
            return SessionManager.get(message)

        sessions = [emit("quiz.ask", Session(sid)) for sid in ("a", "b")]
        for session in sessions:
            session = emit("quiz.reset", session)
            self.assertFalse(skill.intent_layers.is_active("question", session),
                             session.session_id)


if __name__ == "__main__":
    unittest.main()
