"""IntentLayers.active_layers reads the session of the current message."""
import threading
import unittest
from unittest.mock import patch

from ovos_bus_client import Message
from ovos_bus_client.session import Session, SessionManager
from ovos_utils.fakebus import FakeBus

from ovos_workshop.decorators import layer_intent
from ovos_workshop.intents import IntentBuilder
from ovos_workshop.skills.ovos import OVOSSkill


class Quiz(OVOSSkill):
    def initialize(self):
        self.seen = []
        self.add_event("quiz.ask", self.handle_ask)
        self.add_event("quiz.list", self.handle_list)
        self.add_event("quiz.close_deep", self.handle_close_deep)
        self.add_event("quiz.close_in_thread", self.handle_close_in_thread)
        self.intent_layers.deactivate_layer("question")

    def deep(self, frames, call):
        if frames:
            self.deep(frames - 1, call)
        else:
            call()

    def handle_close_deep(self, message):
        self.deep(15, lambda: self.intent_layers.deactivate_layer("question"))

    def handle_close_in_thread(self, message):
        thread = threading.Thread(
            target=lambda: self.intent_layers.reset(message))
        thread.start()
        thread.join()

    @layer_intent(IntentBuilder("yes").require("YesKeyword"), "question")
    def handle_yes(self, message):
        pass

    def handle_ask(self, message):
        self.intent_layers.activate_layer("question")

    def handle_list(self, message):
        self.seen.append(self.intent_layers.active_layers)


class TestActiveLayersPerSession(unittest.TestCase):
    def setUp(self):
        SessionManager.get_default_session().clear_intent_context()
        self.addCleanup(SessionManager.get_default_session().clear_intent_context)
        self.bus = FakeBus()
        self.skill = Quiz(skill_id="quiz.test", bus=self.bus)
        self.addCleanup(self.skill.default_shutdown)

    def emit(self, topic, session):
        message = Message(topic, context={"session": session.serialize()})
        self.bus.emit(message)
        return SessionManager.get(message)

    def test_each_session_reads_its_own_layers(self):
        asked = self.emit("quiz.ask", Session("a"))
        self.emit("quiz.list", asked)
        self.emit("quiz.list", Session("b"))
        self.assertEqual(self.skill.seen, [["quiz.test:question"], []])
        # no message: the default session, where nothing was activated
        self.assertEqual(self.skill.intent_layers.active_layers, [])

    def test_a_call_without_a_message_reads_the_default_session(self):
        self.skill.intent_layers.activate_layer("question")
        self.assertEqual(self.skill.intent_layers.active_layers,
                         ["quiz.test:question"])
        SessionManager.get_default_session().clear_intent_context()
        self.assertEqual(self.skill.intent_layers.active_layers, [])

    def test_a_layer_of_another_skill_with_the_same_name_does_not_count(self):
        other = Quiz(skill_id="other.test", bus=self.bus)
        self.addCleanup(other.default_shutdown)
        other.intent_layers.activate_layer("question")
        self.assertEqual(other.intent_layers.active_layers,
                         ["other.test:question"])
        self.assertEqual(self.skill.intent_layers.active_layers, [])
        self.assertFalse(self.skill.intent_layers.is_active("question"))

    def test_a_call_deep_in_a_handler_changes_the_session_of_the_message(self):
        for topic in ("quiz.close_deep", "quiz.close_in_thread"):
            asked = self.emit("quiz.ask", Session("a"))
            closed = self.emit(topic, asked)
            self.assertFalse(self.skill.intent_layers.is_active("question", closed),
                             topic)

    def test_a_change_without_a_message_warns_once_the_skill_is_ready(self):
        with patch("ovos_workshop.decorators.layers.LOG.warning") as warning:
            # the logger is shared with other modules: keep the layer ones
            def missing():
                return [c.args[0] for c in warning.call_args_list
                        if "no message found" in c.args[0]]

            skill = Quiz(skill_id="start.test", bus=self.bus)
            self.addCleanup(skill.default_shutdown)
            self.assertEqual(missing(), [])
            skill.intent_layers.activate_layer("question")
            self.assertEqual(len(missing()), 1)
            self.assertIn("start.test:question", missing()[0])

    def test_a_change_to_the_list_has_no_effect(self):
        self.skill.intent_layers.active_layers.append("quiz.test:question")
        self.assertEqual(self.skill.intent_layers.active_layers, [])
        self.assertFalse(self.skill.intent_layers.is_active("question"))


if __name__ == "__main__":
    unittest.main()
