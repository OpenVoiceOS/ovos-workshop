"""A stop kills a killable handler and calls stop() once, for each kill topic."""
import threading
import unittest

from ovos_bus_client.message import Message
from ovos_bus_client.session import SessionManager
from ovos_utils.fakebus import FakeBus

from ovos_workshop.decorators.killable import killable_intent
from ovos_workshop.skills.ovos import OVOSSkill

SKILL_ID = "stop.once.skill"
WAIT = 5


class _CountSkill(OVOSSkill):
    def __init__(self, call_stop=True):
        self.stop_calls = 0
        self.started = threading.Event()
        self.callback_ran = threading.Event()
        self.emitted = []
        super().__init__(bus=FakeBus(), skill_id=SKILL_ID)
        self.bus.on("message", lambda raw: self.emitted.append(Message.deserialize(raw).msg_type))

        @killable_intent(callback=self.on_killed, call_stop=call_stop)
        def handler(skill, message):
            skill.started.set()
            while True:  # short waits: the kill exception lands between them
                threading.Event().wait(0.02)

        self.handler = handler

    def on_killed(self):
        self.callback_ran.set()

    def stop(self):
        self.stop_calls += 1
        return True

    def start(self):
        context = {"session": SessionManager.get().serialize()}
        self.thread = self.handler(self, Message("intent", context=context))
        assert self.started.wait(WAIT)
        self.emitted.clear()
        return context

    def kill(self, topic, context):
        self.bus.emit(Message(topic, context=context))
        self.thread.join(WAIT)
        assert self.callback_ran.wait(WAIT)


class TestStopOnce(unittest.TestCase):

    def test_targeted_stop_calls_stop_once(self):
        skill = _CountSkill()
        context = skill.start()
        skill.kill(f"{SKILL_ID}.stop", context)
        self.assertFalse(skill.thread.is_alive())
        self.assertEqual(skill.stop_calls, 1)
        self.assertEqual(skill.emitted.count(f"{SKILL_ID}.stop.response"), 1)

    def test_global_stop_calls_stop_once(self):
        skill = _CountSkill()
        context = skill.start()
        skill.kill("ovos.stop", context)
        self.assertFalse(skill.thread.is_alive())
        self.assertEqual(skill.stop_calls, 1)

    def test_abort_execution_calls_stop_once(self):
        skill = _CountSkill()
        context = skill.start()
        skill.kill("mycroft.skills.abort_execution", context)
        self.assertFalse(skill.thread.is_alive())
        self.assertEqual(skill.stop_calls, 1)

    def test_call_stop_false_targeted_stop_calls_stop_once(self):
        skill = _CountSkill(call_stop=False)
        context = skill.start()
        skill.kill(f"{SKILL_ID}.stop", context)
        self.assertEqual(skill.stop_calls, 1)

    def test_call_stop_false_abort_execution_calls_stop_never(self):
        skill = _CountSkill(call_stop=False)
        context = skill.start()
        skill.kill("mycroft.skills.abort_execution", context)
        self.assertEqual(skill.stop_calls, 0)

    def test_targeted_stop_without_running_handler_calls_stop_once(self):
        skill = _CountSkill()
        context = {"session": SessionManager.get().serialize()}
        skill.bus.emit(Message(f"{SKILL_ID}.stop", context=context))
        self.assertEqual(skill.stop_calls, 1)
        self.assertEqual(skill.emitted.count(f"{SKILL_ID}.stop.response"), 1)


if __name__ == "__main__":
    unittest.main()
