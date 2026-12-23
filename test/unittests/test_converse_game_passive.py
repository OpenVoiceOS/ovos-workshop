"""ConversationalGameSkill and PassiveSkill take part in the converse poll (#748)."""
import os
import tempfile
import time
import unittest

from ovos_bus_client import Message
from ovos_bus_client.session import Session
from unittest.mock import patch

import pytest
from ovos_utils.fakebus import FakeBus

from ovos_workshop.skills.ovos import OVOSSkill

from ovos_workshop.skills.game_skill import ConversationalGameSkill
from ovos_workshop.skills.passive import PassiveSkill


class MoonGame(ConversationalGameSkill):
    def __init__(self, *args, **kwargs):
        self.commands = []
        super().__init__(*args, skill_voc_filename="moon", **kwargs)

    def on_play_game(self):
        pass

    def on_stop_game(self):
        pass

    def on_game_command(self, utterance, lang):
        self.commands.append((utterance, lang))


class Listener(PassiveSkill):
    def __init__(self, *args, **kwargs):
        self.heard = []
        super().__init__(*args, **kwargs)

    def handle_utterance(self, utterances, lang="en-us"):
        self.heard.append((utterances, lang))


def wait_for(cond, timeout=5):
    end = time.monotonic() + timeout
    while not cond() and time.monotonic() < end:
        time.sleep(0.05)
    return cond()


class ConverseCase(unittest.TestCase):
    cls = None
    skill_id = "conv.test"

    def setUp(self):
        self.bus = FakeBus()
        self.pongs, self.responses = [], []
        self.bus.on("skill.converse.pong", self.pongs.append)
        self.bus.on("ovos.converse.pong", self.pongs.append)
        self.bus.on("skill.converse.response", self.responses.append)
        self.skill = self.cls(skill_id=self.skill_id, bus=self.bus)
        self.addCleanup(self.skill.default_shutdown)

    def ping(self):
        self.pongs.clear()
        self.bus.emit(Message(f"{self.skill_id}.converse.ping",
                              {"utterances": ["hello"], "lang": "en-US"},
                              {"skill_id": self.skill_id}))
        return [p.data for p in self.pongs]

    def broadcast_ping(self):
        self.pongs.clear()
        session = Session(session_id="s1")
        session.converse_handlers = [{"skill_id": self.skill_id, "activated_at": time.time()}]
        self.bus.emit(Message("ovos.converse.ping", {"utterances": ["hello"], "lang": "en-US"},
                              {"session": session.serialize(), "utterance_id": "u1"}))
        return [p.data for p in self.pongs]

    def request(self):
        self.responses.clear()
        self.bus.emit(Message(f"{self.skill_id}.converse.request",
                              {"utterances": ["go north"], "lang": "en-US"},
                              {"skill_id": self.skill_id}))
        self.assertTrue(wait_for(lambda: self.responses))
        time.sleep(0.2)
        return [r.data for r in self.responses]


class TestConversationalGameSkill(ConverseCase):
    cls = MoonGame
    skill_id = "moon.test"

    def test_no_game_declines(self):
        self.assertEqual(self.ping(), [{"skill_id": self.skill_id, "can_handle": False}])
        self.assertEqual(self.broadcast_ping(), [{"skill_id": self.skill_id, "result": False}])

    def test_playing_game_accepts(self):
        self.skill._playing.set()
        self.assertEqual(self.ping(), [{"skill_id": self.skill_id, "can_handle": True}])
        self.assertEqual(self.broadcast_ping(), [{"skill_id": self.skill_id, "result": True}])

    def test_a_request_to_play_this_game_declines(self):
        res = tempfile.TemporaryDirectory()
        self.addCleanup(res.cleanup)
        os.makedirs(os.path.join(res.name, "locale", "en-US"))
        with open(os.path.join(res.name, "locale", "en-US", "moon.voc"), "w") as f:
            f.write("moon game\n")
        skill = MoonGame(skill_id="named.test", bus=self.bus,
                         resources_dir=res.name)
        self.addCleanup(skill.default_shutdown)
        skill._playing.set()

        for utterance, skills, claimed in (
                ("play moon game", ["named.test"], False),
                ("play the ace", [], True),
                ("play some jazz", [], True),
                # the match of a sentence with no play request lists no skills
                ("i like the moon game", None, True),
                # OCP compares by substring: the whole name must be a word
                ("play the moon gamer", ["named.test"], True)):
            intent = {"skill_id": "ovos.common_play", "intent_name": "ocp:play"}
            if skills is not None:
                intent["skills"] = skills
            message = Message("ovos.converse.ping",
                              {"utterances": [utterance], "lang": "en-US"})
            with patch.object(OVOSSkill, "_probe_intent", return_value=intent):
                self.assertEqual(skill.can_converse(message), claimed,
                                 utterance)

    def test_paused_game_declines(self):
        self.skill._playing.set()
        self.skill._paused.set()
        self.assertEqual(self.ping(), [{"skill_id": self.skill_id, "can_handle": False}])

    def test_missing_or_empty_utterances_decline(self):
        self.skill._playing.set()
        for data in ({"utterances": [], "lang": "en-US"}, {"lang": "en-US"}):
            self.pongs.clear()
            self.bus.emit(Message(f"{self.skill_id}.converse.ping", data, {"skill_id": self.skill_id}))
            self.assertEqual([p.data for p in self.pongs],
                             [{"skill_id": self.skill_id, "can_handle": False}])

    def test_probe_skips_common_query_and_fallback_with_short_timeout(self):
        self.skill._playing.set()
        with patch.object(OVOSSkill, "_probe_intent", return_value=None) as match:
            self.ping()
        kwargs = match.call_args.kwargs
        self.assertLess(kwargs["timeout"], 0.5)
        self.assertTrue({"converse", "common-query", "fallback"} <= set(kwargs["exclude_pipeline"]))

    def test_own_intent_declines(self):
        self.skill._playing.set()
        with patch.object(OVOSSkill, "_probe_intent",
                          return_value={"skill_id": self.skill_id}) as match:
            self.assertEqual(self.ping(), [{"skill_id": self.skill_id, "can_handle": False}])
        self.assertIn("converse", match.call_args.kwargs["exclude_pipeline"])
        self.assertEqual(match.call_args.args[1], "hello")

    def test_player_controls_are_not_taken_as_moves(self):
        self.skill._playing.set()
        for intent_name, claimed in (("ocp:pause", False),
                                     ("ocp:save_game", False), ("ocp:load_game", False),
                                     ("ocp:play", True)):
            reply = {"intent": {"skill_id": "ovos.common_play", "intent_name": intent_name}}
            answer = lambda m: self.bus.emit(m.reply("intent.service.intent.reply", reply))
            self.bus.on("intent.service.intent.get", answer)
            self.assertEqual(self.ping(), [{"skill_id": self.skill_id, "can_handle": claimed}], intent_name)
            self.bus.remove("intent.service.intent.get", answer)

    def test_request_pipes_utterance_to_game(self):
        self.skill._playing.set()
        self.assertEqual(self.request(), [{"skill_id": self.skill_id, "result": True}])
        self.assertTrue(wait_for(lambda: self.skill.commands))
        self.assertEqual(self.skill.commands, [("go north", "en-US")])

    def test_activate_is_defined(self):
        activations = []
        self.bus.on("intent.service.skills.activate", activations.append)
        self.skill.activate()
        self.assertEqual([a.data["skill_id"] for a in activations], [self.skill_id])


@pytest.mark.filterwarnings("ignore:.*PassiveSkill is deprecated:DeprecationWarning")
class TestPassiveSkill(ConverseCase):
    cls = Listener
    skill_id = "passive.test"

    def test_ping_gets_one_declining_pong(self):
        self.assertEqual(self.ping(), [{"skill_id": self.skill_id, "can_handle": False}])
        self.assertEqual(self.broadcast_ping(), [{"skill_id": self.skill_id, "result": False}])

    def test_request_reaches_handle_utterance_and_declines(self):
        self.assertEqual(self.request(), [{"skill_id": self.skill_id, "result": False}])
        self.assertEqual(self.skill.heard, [(["go north"], "en-US")])


if __name__ == "__main__":
    unittest.main()
