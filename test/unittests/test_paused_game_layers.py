"""A paused game takes no answer: its intent layers are off until the resume."""
import unittest

from ovos_bus_client import Message
from ovos_bus_client.session import Session, SessionManager
from ovos_utils.fakebus import FakeBus

from ovos_workshop.decorators import layer_intent
from ovos_workshop.intents import IntentBuilder
from ovos_workshop.skills.game_skill import ConversationalGameSkill


class QuizGame(ConversationalGameSkill):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, skill_voc_filename="quiz", **kwargs)

    def initialize(self):
        self.add_event("quiz.ask", self.handle_ask)

    @layer_intent(IntentBuilder("yes").require("YesKeyword"), "question")
    def handle_yes(self, message):
        pass

    def handle_ask(self, message):
        self.intent_layers.activate_layer("question")

    def on_play_game(self):
        pass

    def on_stop_game(self):
        pass

    def on_game_command(self, utterance, lang):
        pass


class TestPausedGameLayers(unittest.TestCase):
    def setUp(self):
        self.bus = FakeBus()
        self.skill = QuizGame(skill_id="quiz.test", bus=self.bus)
        self.addCleanup(self.skill.default_shutdown)
        self.session = Session("quiz")
        self.emit("ovos.common_play.quiz.test.play")

    def emit(self, topic):
        """Send a message of the session, keep the session the skill leaves."""
        message = Message(topic, context={"session": self.session.serialize()})
        self.bus.emit(message)
        self.session = SessionManager.get(message)

    def layer_is_active(self):
        return self.skill.intent_layers.is_active("question", self.session)

    def test_pause_turns_the_layer_off_and_resume_turns_it_on(self):
        self.emit("quiz.ask")
        self.assertTrue(self.layer_is_active())
        self.emit("ovos.common_play.quiz.test.pause")
        self.assertFalse(self.layer_is_active())
        self.emit("ovos.common_play.quiz.test.resume")
        self.assertTrue(self.layer_is_active())

    def test_resume_does_not_turn_on_a_layer_that_was_off(self):
        self.emit("ovos.common_play.quiz.test.pause")
        self.emit("ovos.common_play.quiz.test.resume")
        self.assertFalse(self.layer_is_active())


if __name__ == "__main__":
    unittest.main()
