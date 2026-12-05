"""A game skill converses through real ovos-core (MiniCroft): its own intents
fire, every other utterance goes to the game, and with no game both skills
match normally."""
import time
import unittest

from ovos_bus_client.message import Message
from ovos_bus_client.session import Session, SessionManager
from ovos_utils.log import LOG

from ovos_workshop.intents import IntentBuilder
from ovos_workshop.skills.game_skill import ConversationalGameSkill
from ovos_workshop.skills.ovos import OVOSSkill
from ovoscope import get_minicroft, ADAPT_PIPELINE, CONVERSE_PIPELINE

GAME_ID = "moon.game.e2e"
OTHER_ID = "other.e2e"
EVENTS = []
GAMES = []


class E2EGame(ConversationalGameSkill):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, skill_voc_filename="game", **kwargs)

    def initialize(self):
        GAMES.append(self)
        self.register_vocabulary("hint", "HintKeyword")
        self.register_intent(IntentBuilder("hint").require("HintKeyword").build(), self.handle_hint)

    def handle_hint(self, message):
        EVENTS.append(("game_intent", None))

    def on_play_game(self):
        pass

    def on_stop_game(self):
        pass

    def on_game_command(self, utterance, lang):
        EVENTS.append(("game_command", utterance))


class E2EOther(OVOSSkill):
    def initialize(self):
        self.register_vocabulary("weather", "WeatherKeyword")
        self.register_intent(IntentBuilder("weather").require("WeatherKeyword").build(), self.handle_weather)

    def handle_weather(self, message):
        EVENTS.append(("other_intent", None))


class TestConverseGameE2E(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        LOG.set_level("ERROR")
        cls._saved_bus = SessionManager.bus
        cls.mc = get_minicroft([GAME_ID, OTHER_ID],
                               extra_skills={GAME_ID: E2EGame, OTHER_ID: E2EOther},
                               default_pipeline=CONVERSE_PIPELINE + ADAPT_PIPELINE[:1])
        cls.game = GAMES[-1]

    @classmethod
    def tearDownClass(cls):
        cls.mc.stop()
        SessionManager.bus = cls._saved_bus

    def say(self, utterance, expected):
        EVENTS.clear()
        self.mc.bus.emit(Message("recognizer_loop:utterance",
                                 {"utterances": [utterance], "lang": "en-us"}))
        end = time.monotonic() + 15
        while len(EVENTS) < 1 and time.monotonic() < end:
            time.sleep(0.1)
        time.sleep(1.0)
        self.assertEqual(EVENTS, expected)

    def play(self):
        self.game._playing.set()
        self.game.activate()
        time.sleep(1.0)

    def test_playing_game(self):
        self.play()
        try:
            self.say("hint", [("game_intent", None)])
            self.say("what is the weather", [("game_command", "what is the weather")])
            self.say("qwzx blorp", [("game_command", "qwzx blorp")])
        finally:
            self.game._playing.clear()
            self.game.deactivate()

    def test_no_game(self):
        self.game._playing.clear()
        self.say("hint", [("game_intent", None)])
        self.say("weather", [("other_intent", None)])


if __name__ == "__main__":
    unittest.main()
