"""ovos-workshop #778: ``send_stop_signal`` sends a speech stop twice, the
second 0.5 s after the first. The audio service drops the speech it holds when
a speech stop arrives, so the second one can remove the confirmation of the
stop. The context of the causing message is kept (fixed by #783).

The one-stop rule is a strict expected failure until the owner decides the
fate of the second emit (roadmap items 1.10 and 5: ``send_stop_signal`` goes
at stage 5). Then the marker comes off, or the test goes with the method.
"""
import unittest
from unittest.mock import patch

import pytest
from ovos_bus_client.message import Message
from ovos_utils.fakebus import FakeBus

from ovos_workshop.skills.ovos import OVOSSkill

SPEECH_STOP = "mycroft.audio.speech.stop"


class _Skill(OVOSSkill):
    pass


class TestSendStopSignal(unittest.TestCase):
    def setUp(self):
        self.bus = FakeBus()
        self.skill = _Skill(bus=self.bus, skill_id="test.skill")
        self.sent = []
        self.bus.on("message", lambda m: self.sent.append(Message.deserialize(m)))
        self.cause = Message("stop.cause", context={"session": {"session_id": "s1"}})

    def _call(self):
        with patch("ovos_workshop.skills.ovos.dig_for_message",
                   return_value=self.cause), \
                patch("ovos_workshop.skills.ovos.Event.wait"):
            self.skill.send_stop_signal()
        return [m for m in self.sent if m.msg_type == SPEECH_STOP]

    def test_speech_stops_keep_the_context_of_the_cause(self):
        stops = self._call()
        self.assertTrue(stops)
        for stop in stops:
            self.assertEqual(stop.context["session"]["session_id"], "s1")

    @pytest.mark.xfail(strict=True, raises=AssertionError,
                       reason="ovos-workshop #778: second speech "
                               "stop 0.5 s after the first")
    def test_one_speech_stop_per_call(self):
        self.assertEqual(len(self._call()), 1)
