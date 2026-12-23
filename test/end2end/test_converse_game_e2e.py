"""A game skill converses through real ovos-core (MiniCroft): its own intents
fire, every other utterance goes to the game, and with no game both skills
match normally."""
import threading
import time
import unittest

from ovos_bus_client.message import Message
from ovos_bus_client.session import Session, SessionManager
from ovos_utils.log import LOG

from ovos_workshop.decorators import common_query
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


class SpeakingGame(E2EGame):
    def on_play_game(self):
        self.speak("the game starts")


class TestPlayedGameE2E(unittest.TestCase):
    """The words said after "play" reach the game (#837)."""

    PIPELINE = CONVERSE_PIPELINE + ADAPT_PIPELINE[:1]

    @classmethod
    def setUpClass(cls):
        LOG.set_level("ERROR")
        cls._saved_bus = SessionManager.bus
        cls.mc = get_minicroft([GAME_ID], extra_skills={GAME_ID: SpeakingGame},
                               default_pipeline=cls.PIPELINE)
        cls.game = GAMES[-1]
        time.sleep(1.0)

    @classmethod
    def tearDownClass(cls):
        cls.mc.stop()
        SessionManager.bus = cls._saved_bus

    def first_word(self, session):
        """Play the game, then say a word with the session that the client has."""
        heard = []
        self.mc.bus.on("speak", heard.append)
        self.addCleanup(self.mc.bus.remove, "speak", heard.append)
        self.addCleanup(self.game._playing.clear)
        EVENTS.clear()
        self.mc.bus.emit(Message(f"ovos.common_play.{GAME_ID}.play", {},
                                 {"session": session.serialize(),
                                  "skill_id": "ovos.common_play"}))
        time.sleep(2.0)
        # the client keeps the session of the last thing it heard
        self.mc.bus.emit(Message("recognizer_loop:utterance",
                                 {"utterances": ["banana"], "lang": "en-us"},
                                 {"session": heard[-1].context["session"]}))
        end = time.monotonic() + 10
        while not EVENTS and time.monotonic() < end:
            time.sleep(0.1)
        self.assertEqual(EVENTS, [("game_command", "banana")])

    def test_the_default_session_gets_its_first_word(self):
        self.addCleanup(self.game.deactivate)
        self.first_word(SessionManager.get_default_session())

    @unittest.expectedFailure  # https://github.com/OpenVoiceOS/ovos-workshop/issues/845
    def test_a_named_session_gets_its_first_word(self):
        session = Session("satellite")
        session.lang = "en-us"
        session.pipeline = self.PIPELINE
        self.first_word(session)


class ThreadedGame(E2EGame):
    """A real bus client runs each handler on its own thread; so does this."""

    def _handle_converse_ack(self, message):
        threading.Thread(target=super()._handle_converse_ack, args=(message,), daemon=True).start()

    def _handle_converse_broadcast_ack(self, message):
        threading.Thread(target=super()._handle_converse_broadcast_ack, args=(message,), daemon=True).start()


class SlowQuery(OVOSSkill):
    @common_query()
    def handle_query(self, phrase, lang):
        EVENTS.append(("cq_called", phrase))
        time.sleep(2)
        return "an answer", 0.9


class TestConverseSlowCommonQueryE2E(unittest.TestCase):
    """The own-intent probe must not run the common-query stage: a slow
    common-query skill would push the game's pong past the 0.5 s poll window."""

    @classmethod
    def setUpClass(cls):
        LOG.set_level("ERROR")
        cls._saved_bus = SessionManager.bus
        pipeline = (CONVERSE_PIPELINE + ADAPT_PIPELINE[:1] +
                    ["ovos-common-query-pipeline-plugin", "ovos-fallback-pipeline-plugin-low"])
        cls.pipeline = pipeline
        cls.mc = get_minicroft([GAME_ID, "slow.cq.e2e"],
                               extra_skills={GAME_ID: ThreadedGame, "slow.cq.e2e": SlowQuery},
                               default_pipeline=pipeline)
        cls.game = GAMES[-1]
        time.sleep(1.5)

    @classmethod
    def tearDownClass(cls):
        cls.mc.stop()
        SessionManager.bus = cls._saved_bus

    def test_unmatched_utterance_reaches_game_without_common_query(self):
        EVENTS.clear()
        self.game._playing.set()
        try:
            session = Session("e2e-slow-cq")
            session.lang = "en-us"
            session.pipeline = self.pipeline
            session.converse_handlers = [{"skill_id": GAME_ID, "activated_at": time.time()}]
            self.mc.bus.emit(Message("ovos.utterance.handle",
                                     {"utterances": ["what is the moon"], "lang": "en-us"},
                                     {"session": session.serialize()}))
            end = time.monotonic() + 10
            while ("game_command", "what is the moon") not in EVENTS and time.monotonic() < end:
                time.sleep(0.1)
            time.sleep(3)
        finally:
            self.game._playing.clear()
        self.assertEqual(EVENTS, [("game_command", "what is the moon")])


if __name__ == "__main__":
    unittest.main()
