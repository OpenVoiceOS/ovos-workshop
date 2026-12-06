"""A skill hears the stop broadcast and the listener record events on the spec topics.

The handlers are bound to the spec names. The bus bridge delivers a legacy
frame to them while `modernize` is on, so a skill reacts to `ovos.stop` in
each flag state, and to `mycroft.stop` unless the bridge is off.
"""
import threading
import time
import unittest

from ovos_bus_client.message import Message
from ovos_bus_client.session import Session
from ovos_utils.fakebus import FakeBus

from ovos_workshop.skills.common_play import OVOSCommonPlaybackSkill
from ovos_workshop.skills.ovos import OVOSSkill

SKILL_ID = "stop.binding.skill"


class _StopSkill(OVOSSkill):
    def __init__(self, bus):
        self.stops = 0
        super().__init__(bus=bus, skill_id=SKILL_ID)

    def stop(self):
        self.stops += 1
        return True


class TestStopBinding(unittest.TestCase):
    # (modernize, emit_legacy, wire topic) -> the skill reacts
    CELLS = {
        (True, True, "ovos.stop"): True,
        (True, True, "mycroft.stop"): True,
        (True, False, "ovos.stop"): True,
        (True, False, "mycroft.stop"): True,
        (False, True, "ovos.stop"): True,
        (False, True, "mycroft.stop"): False,
        (False, False, "ovos.stop"): True,
        (False, False, "mycroft.stop"): False,
    }

    def test_global_stop_reaches_the_skill(self):
        for (modernize, emit_legacy, wire), reacts in self.CELLS.items():
            with self.subTest(modernize=modernize, emit_legacy=emit_legacy, wire=wire):
                bus = FakeBus(modernize=modernize, emit_legacy=emit_legacy)
                skill = _StopSkill(bus)
                emitted = []
                bus.on("message", lambda raw: emitted.append(Message.deserialize(raw).msg_type))
                bus.emit(Message(wire))
                self.assertEqual(skill.stops, int(reacts))
                self.assertEqual(emitted.count(f"{SKILL_ID}.stop.response"), int(reacts))

    def test_global_stop_ends_an_ocp_search(self):
        for (modernize, emit_legacy, wire), reacts in self.CELLS.items():
            with self.subTest(modernize=modernize, emit_legacy=emit_legacy, wire=wire):
                skill = OVOSCommonPlaybackSkill(
                    bus=FakeBus(modernize=modernize, emit_legacy=emit_legacy),
                    skill_id="stop.binding.ocp")
                skill._stop_event.clear()
                skill.bus.emit(Message(wire))
                self.assertEqual(skill._stop_event.is_set(), reacts)

    def test_a_spec_record_event_extends_the_get_response_wait(self):
        bus = FakeBus(modernize=False, emit_legacy=False)
        skill = _StopSkill(bus)
        session = Session("record-session")
        skill._OVOSSkill__responses[session.session_id] = []
        context = {"session": session.serialize()}
        threading.Timer(0.6, bus.emit,
                        (Message("ovos.listener.record.started", context=context),)).start()
        skill.config_core = {"skills": {"get_response_timeout": 1}}
        start = time.monotonic()
        answer = skill._OVOSSkill__get_response(session)
        waited = time.monotonic() - start
        self.assertEqual(answer, [])
        # 1 s with no event; the event at 0.6 s starts the 1 s again
        self.assertGreaterEqual(waited, 1.5)
        self.assertEqual(bus.ee.listeners("ovos.listener.record.started"), [])
        self.assertEqual(bus.ee.listeners("ovos.listener.record.ended"), [])


if __name__ == "__main__":
    unittest.main()
