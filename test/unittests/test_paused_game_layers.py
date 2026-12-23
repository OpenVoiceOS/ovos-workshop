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


    def test_a_new_game_drops_the_layers_of_a_pause(self):
        self.emit("quiz.ask")
        self.emit("ovos.common_play.quiz.test.pause")
        self.emit("ovos.common_play.quiz.test.play")
        self.emit("ovos.common_play.quiz.test.pause")
        self.emit("ovos.common_play.quiz.test.resume")
        self.assertFalse(self.layer_is_active())


class MenuGame(QuizGame):
    def initialize(self):
        super().initialize()
        self.paused_with = []

    @layer_intent(IntentBuilder("menu").require("MenuKeyword"), "menu")
    def handle_menu(self, message):
        pass

    def on_pause_game(self, message):
        self.paused_with.append(message.msg_type)
        self.intent_layers.activate_layer("menu")

    def on_resume_game(self, message):
        self.paused_with.append(message.msg_type)


class TestSecondPause(unittest.TestCase):
    """A "pause" while the game is paused, with a pause menu on."""

    def setUp(self):
        self.bus = FakeBus()
        self.skill = MenuGame(skill_id="menu.test", bus=self.bus)
        self.addCleanup(self.skill.default_shutdown)
        self.session = Session("menu")
        self.emit("ovos.common_play.menu.test.play")

    def emit(self, topic):
        message = Message(topic, context={"session": self.session.serialize()})
        self.bus.emit(message)
        self.session = SessionManager.get(message)

    def is_active(self, layer):
        return self.skill.intent_layers.is_active(layer, self.session)

    def test_keeps_the_layers_of_the_first_pause(self):
        self.emit("quiz.ask")
        self.emit("ovos.common_play.menu.test.pause")
        self.emit("ovos.common_play.menu.test.pause")
        self.assertTrue(self.is_active("menu"))
        self.emit("ovos.common_play.menu.test.resume")
        self.assertTrue(self.is_active("question"))

    def test_without_layers_at_the_first_pause_stores_no_menu(self):
        self.emit("ovos.common_play.menu.test.pause")
        self.emit("ovos.common_play.menu.test.pause")
        self.assertTrue(self.is_active("menu"))
        self.assertEqual(self.skill._paused_layers, {"menu": []})


class TestPauseHandlers(unittest.TestCase):
    def test_the_handlers_get_the_message_and_a_pause_layer_stays_on(self):
        bus = FakeBus()
        skill = MenuGame(skill_id="menu.test", bus=bus)
        self.addCleanup(skill.default_shutdown)
        session = Session("menu")

        for topic in ("play", "pause"):
            message = Message(f"ovos.common_play.menu.test.{topic}",
                              context={"session": session.serialize()})
            bus.emit(message)
            session = SessionManager.get(message)
        self.assertTrue(skill.intent_layers.is_active("menu", session))
        bus.emit(Message("ovos.common_play.menu.test.resume",
                         context={"session": session.serialize()}))
        self.assertEqual(skill.paused_with,
                         ["ovos.common_play.menu.test.pause",
                          "ovos.common_play.menu.test.resume"])


if __name__ == "__main__":
    unittest.main()
