"""The intent layers of a game do not expire while it is played."""
import time
import unittest
from unittest.mock import patch

from ovos_bus_client import Message
from ovos_bus_client.session import Session, SessionManager
from ovos_utils.fakebus import FakeBus

from ovos_workshop.decorators import layer_intent
from ovos_workshop.intents import IntentBuilder
from ovos_workshop.skills.game_skill import ConversationalGameSkill

SKILL = "game.test"
KEY = f"{SKILL}:layer_question"
PLAY = f"ovos.common_play.{SKILL}.play"


class Game(ConversationalGameSkill):
    def initialize(self):
        self.ask_on_play = True
        self.add_event("game.ask", self.handle_ask)
        self.add_event("game.win", self.handle_win)

    @layer_intent(IntentBuilder("yes").require("YesKeyword"), "question")
    def handle_yes(self, message):
        pass

    def handle_ask(self, message):
        self.intent_layers.activate_layer("question")

    def handle_win(self, message):
        self.stop_game()

    def on_play_game(self):
        if self.ask_on_play:
            self.intent_layers.activate_layer("question")

    def on_stop_game(self):
        pass

    def on_game_command(self, utterance, lang):
        pass


class TestGameLayerDecay(unittest.TestCase):
    def setUp(self):
        SessionManager.get_default_session().clear_intent_context()
        self.addCleanup(SessionManager.get_default_session().clear_intent_context)
        self.bus = FakeBus()
        self.skill = Game(skill_voc_filename="game", skill_id=SKILL, bus=self.bus)
        self.addCleanup(self.skill.default_shutdown)
        self.sent = []
        for topic in ("add_context", "ovos.session.sync"):
            self.bus.on(topic, self.sent.append)

    def emit(self, topic, session):
        message = Message(topic, context={"session": session.serialize()})
        self.bus.emit(message)
        return SessionManager.get(message)

    def entry(self, session):
        return (session.intent_context or {}).get(KEY)

    def test_a_layer_of_a_played_game_has_no_decay_field(self):
        session = self.emit(PLAY, Session("a"))
        self.assertEqual(self.entry(session), {"value": "layer_question"})

    def test_add_context_carries_the_session_with_the_entry(self):
        """The orchestrator keeps the decay of the entry it is told about."""
        for session in (Session("a"), SessionManager.get_default_session()):
            self.sent.clear()
            self.emit(PLAY, session)
            self.assertEqual([m.msg_type for m in self.sent], ["add_context"],
                             session.session_id)
            carried = self.sent[0].context["session"]
            self.assertEqual(carried["session_id"], session.session_id)
            self.assertEqual(carried["intent_context"][KEY],
                             {"value": "layer_question"})

    def test_the_layer_outlasts_the_context_timeout(self):
        # `patch.dict` on Configuration() would leave the value in its patch
        # layer for the tests that run later
        with patch("ovos_workshop.intents.Configuration",
                   return_value={"context": {"timeout": 0.0001}}):
            session = self.emit(PLAY, Session("a"))
            time.sleep(0.05)
            self.assertTrue(
                self.skill.intent_layers.is_active("question", session))

    def test_stop_and_the_end_of_the_game_remove_the_layer(self):
        for topic in (f"ovos.common_play.{SKILL}.stop", "game.win"):
            session = self.emit(PLAY, Session("a"))
            self.assertIsNotNone(self.entry(session))
            session = self.emit(topic, session)
            self.assertIsNone(self.entry(session), topic)

    def test_a_game_that_ends_leaves_the_layer_of_the_other_player(self):
        alice = self.emit(PLAY, Session("alice"))
        bob = self.emit(PLAY, Session("bob"))
        # the game of bob ends by itself
        bob = self.emit("game.win", bob)
        self.assertFalse(self.skill.intent_layers.is_active("question", bob))
        self.assertTrue(self.skill.intent_layers.is_active("question", alice))

    def test_shutdown_removes_the_layer_of_the_default_session(self):
        session = self.emit(PLAY, SessionManager.get_default_session())
        self.assertIsNotNone(self.entry(session))
        self.skill.default_shutdown()
        self.assertIsNone(self.entry(SessionManager.get_default_session()))

    def test_a_new_game_drops_the_layer_of_an_earlier_one(self):
        self.skill.ask_on_play = False
        stale = Session("a")
        stale.set_intent_context("layer_question", "layer_question",
                                 scope="private", owner_id=SKILL)
        session = self.emit(PLAY, stale)
        self.assertIsNone(self.entry(session))

    def test_a_layer_set_outside_a_game_expires(self):
        session = self.emit("game.ask", Session("a"))
        self.assertIn("expires_at", self.entry(session))


if __name__ == "__main__":
    unittest.main()
