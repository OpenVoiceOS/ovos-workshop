"""A running game is restarted only by a request to play it: the real OCP
matcher answers "ocp:play" for more sentences than that."""
import os
import tempfile
import time
import unittest

from ovos_bus_client.message import Message
from ovos_bus_client.session import Session, SessionManager
from ovos_utils.log import LOG
from ovoscope import get_minicroft, ADAPT_PIPELINE

from ovos_workshop.skills.game_skill import ConversationalGameSkill

GAME_ID = "replay.game.e2e"
PIPELINE = (["ovos-ocp-pipeline-plugin-high"] + ADAPT_PIPELINE[:1] +
            ["ovos-ocp-pipeline-plugin-medium"])
GAMES = []


class MoonGame(ConversationalGameSkill):
    # no converse poll here, so the probe can wait on a slow machine
    PROBE_TIMEOUT = 10

    def __init__(self, *args, **kwargs):
        self.res = tempfile.TemporaryDirectory()
        os.makedirs(os.path.join(self.res.name, "locale", "en-US"))
        with open(os.path.join(self.res.name, "locale", "en-US", "moon.voc"),
                  "w") as f:
            f.write("moon game\n")
        super().__init__(*args, skill_voc_filename="moon",
                         resources_dir=self.res.name, **kwargs)
        GAMES.append(self)

    def on_play_game(self):
        pass

    def on_stop_game(self):
        pass

    def on_game_command(self, utterance, lang):
        pass


class TestGameReplayE2E(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        LOG.set_level("ERROR")
        cls._saved_bus = SessionManager.bus
        cls.mc = get_minicroft([GAME_ID], extra_skills={GAME_ID: MoonGame},
                               default_pipeline=PIPELINE)
        cls.game = GAMES[-1]
        time.sleep(1.0)

    @classmethod
    def tearDownClass(cls):
        cls.mc.stop()
        SessionManager.bus = cls._saved_bus
        cls.game.res.cleanup()

    def test_only_a_request_to_play_the_game_is_declined(self):
        session = Session("replay")
        session.lang = "en-US"
        session.pipeline = PIPELINE
        self.game._playing.set()
        self.addCleanup(self.game._playing.clear)
        for utterance, claimed in (("play moon game", False),
                                   ("i like the moon game", True),
                                   ("is this a moon game", True),
                                   ("play chess", True)):
            intent = self.game._probe_intent(utterance, "en-US", 10, None,
                                             session)
            self.assertEqual((intent or {}).get("intent_name"), "ocp:play",
                             utterance)
            message = Message("ovos.converse.ping",
                              {"utterances": [utterance], "lang": "en-US"},
                              {"session": session.serialize()})
            self.assertEqual(self.game.can_converse(message), claimed,
                             utterance)


if __name__ == "__main__":
    unittest.main()
