"""A delegated OCP pause or resume does nothing for a skill that plays nothing."""
import os
import tempfile
import unittest

from ovos_bus_client.message import Message
from ovos_utils.fakebus import FakeBus
from ovos_utils.ocp import PlayerState

from ovos_workshop.decorators.ocp import ocp_pause, ocp_play, ocp_resume
from ovos_workshop.skills.common_play import OVOSCommonPlaybackSkill
from ovos_workshop.skills.game_skill import ConversationalGameSkill

TOPIC = "ovos.common_play.skill.test"
STATE = "ovos.common_play.player.state"


class _Counting(OVOSCommonPlaybackSkill):
    def __init__(self, *args, **kwargs):
        self.calls = []
        super().__init__(*args, **kwargs)

    @ocp_play()
    def play(self, **kw):
        self.calls.append("play")

    @ocp_pause()
    def pause(self, **kw):
        self.calls.append("pause")
        return True

    @ocp_resume()
    def resume(self, **kw):
        self.calls.append("resume")
        return True


class _Game(ConversationalGameSkill):
    def __init__(self, *args, **kwargs):
        self.calls = []
        super().__init__(*args, **kwargs)

    def on_play_game(self):
        self.calls.append("play")

    def on_pause_game(self):
        self.calls.append("pause")

    def on_resume_game(self):
        self.calls.append("resume")

    def on_stop_game(self):
        self.calls.append("stop")

    def on_game_command(self, utterance, lang):
        pass


class TestPauseResumeGuard(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.mkdtemp()
        os.environ["XDG_CONFIG_HOME"] = tmp
        os.environ["XDG_CACHE_HOME"] = tmp
        self.bus = FakeBus()
        self.states = []
        self.bus.on(STATE, lambda m: self.states.append(m.data["state"]))

    def tearDown(self):
        os.environ.pop("XDG_CONFIG_HOME", None)
        os.environ.pop("XDG_CACHE_HOME", None)

    def _pause_resume(self):
        self.bus.emit(Message(f"{TOPIC}.pause"))
        self.bus.emit(Message(f"{TOPIC}.resume"))

    def test_no_play_before(self):
        skill = _Counting(bus=self.bus, skill_id="skill.test")
        self._pause_resume()
        self.assertEqual(skill.calls, [])
        self.assertEqual(self.states, [])
        self.assertFalse(skill._paused.is_set())

    def test_after_play_and_stop(self):
        skill = _Counting(bus=self.bus, skill_id="skill.test")
        self.bus.emit(Message(f"{TOPIC}.play"))
        self.bus.emit(Message(f"{TOPIC}.stop"))
        self.assertEqual(skill.calls, ["play"])
        self.states.clear()
        self._pause_resume()
        self.assertEqual(skill.calls, ["play"])
        self.assertEqual(self.states, [])
        self.assertFalse(skill._paused.is_set())

    def test_while_playing(self):
        skill = _Counting(bus=self.bus, skill_id="skill.test")
        self.bus.emit(Message(f"{TOPIC}.play"))
        self.states.clear()
        self.bus.emit(Message(f"{TOPIC}.pause"))
        self.assertEqual(skill.calls, ["play", "pause"])
        self.assertEqual(self.states, [PlayerState.PAUSED])
        self.assertTrue(skill._paused.is_set())
        self.bus.emit(Message(f"{TOPIC}.resume"))
        self.assertEqual(skill.calls, ["play", "pause", "resume"])
        self.assertEqual(self.states, [PlayerState.PAUSED, PlayerState.PLAYING])
        self.assertFalse(skill._paused.is_set())

    def test_game_ended_by_itself(self):
        skill = _Game(skill_voc_filename="", bus=self.bus, skill_id="skill.test")
        self.bus.emit(Message(f"{TOPIC}.play"))
        self.assertTrue(skill.stop_game())
        self.assertEqual(skill.calls, ["play", "stop"])
        self.states.clear()
        self._pause_resume()
        self.assertEqual(skill.calls, ["play", "stop"])
        self.assertEqual(self.states, [])
        self.assertFalse(skill.is_paused)
