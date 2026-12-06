"""stop_tts of @killable_intent: one speech stop for a kill, and none after an audio stop."""
import threading
import unittest

from ovos_bus_client.message import Message
from ovos_bus_client.session import SessionManager
from ovos_utils.fakebus import FakeBus

from ovos_workshop.decorators.killable import killable_intent

SPEECH_STOPS = ("mycroft.audio.speech.stop", "ovos.audio.stop")
SKILL_ID = "kill.test.skill"


class _Skill:
    skill_id = SKILL_ID

    def __init__(self, stop_tts=True):
        self.bus = FakeBus()
        self.started = threading.Event()
        self.callback_ran = threading.Event()
        self.stop_called = threading.Event()
        self.thread = None

        @killable_intent(callback=self.callback_ran.set, stop_tts=stop_tts)
        def handler(skill, message):
            skill.started.set()
            while True:  # short waits: the kill exception lands between them
                threading.Event().wait(0.02)

        self.handler = handler

    def stop(self):
        self.stop_called.set()

    def start(self):
        self.thread = self.handler(self, Message("intent"))
        assert self.started.wait(5)

    def speech_stops(self, bus_log):
        return [m for m in bus_log if m.msg_type in SPEECH_STOPS]


def _run(kill_topic, stop_tts=True, context=None, audio_stop_utt=None):
    """Kill a running handler. ``audio_stop_utt``: the utterance_id of an
    ``ovos.audio.stop`` that the orchestrator sends before the kill message."""
    skill = _Skill(stop_tts)
    seen = []
    skill.bus.on("message", lambda raw: seen.append(Message.deserialize(raw)))
    skill.start()
    context = context or {"session": SessionManager.get().serialize()}
    if audio_stop_utt:
        skill.bus.emit(Message("ovos.audio.stop",
                               context={**context, "utterance_id": audio_stop_utt}))
        seen.clear()
    kill = Message(kill_topic, context=context)
    skill.bus.emit(kill)
    skill.thread.join(5)
    assert skill.callback_ran.wait(5)
    return skill, kill, skill.speech_stops(seen)


class TestKillableStopTts(unittest.TestCase):
    def _assert_killed(self, skill):
        self.assertFalse(skill.thread.is_alive())
        self.assertTrue(skill.callback_ran.is_set())
        self.assertTrue(skill.stop_called.is_set())

    def _round(self, utt):
        return {"session": SessionManager.get().serialize(), "utterance_id": utt}

    def test_targeted_stop_after_the_audio_stop_of_its_round_sends_none(self):
        skill, _, stops = _run(f"{SKILL_ID}.stop", context=self._round("u1"),
                               audio_stop_utt="u1")
        self._assert_killed(skill)
        self.assertEqual([], stops)

    def test_targeted_stop_with_no_audio_stop_forwards_one(self):
        # an orchestrator that sends the audio stop after the skill confirmed
        ctx = self._round("u1")
        skill, kill, stops = _run(f"{SKILL_ID}.stop", context=ctx)
        self._assert_killed(skill)
        self.assertEqual(["mycroft.audio.speech.stop"], [m.msg_type for m in stops])
        self.assertEqual("u1", stops[0].context["utterance_id"])

    def test_audio_stop_of_another_round_does_not_count(self):
        skill, _, stops = _run(f"{SKILL_ID}.stop", context=self._round("u2"),
                               audio_stop_utt="u1")
        self._assert_killed(skill)
        self.assertEqual(["mycroft.audio.speech.stop"], [m.msg_type for m in stops])

    def test_targeted_stop_with_no_utterance_id_forwards_one(self):
        skill, _, stops = _run(f"{SKILL_ID}.stop")
        self._assert_killed(skill)
        self.assertEqual(["mycroft.audio.speech.stop"], [m.msg_type for m in stops])

    def test_audio_stop_with_no_utterance_id_does_not_count(self):
        skill = _Skill()
        seen = []
        skill.start()
        ctx = {"session": SessionManager.get().serialize()}
        skill.bus.emit(Message("mycroft.audio.speech.stop", context=dict(ctx)))
        skill.bus.on("message", lambda raw: seen.append(Message.deserialize(raw)))
        skill.bus.emit(Message(f"{SKILL_ID}.stop", context=dict(ctx)))
        skill.thread.join(5)
        self.assertFalse(skill.thread.is_alive())
        self.assertEqual(["mycroft.audio.speech.stop"],
                         [m.msg_type for m in skill.speech_stops(seen)])

    def test_global_stop_sends_no_speech_stop(self):
        skill, _, stops = _run("ovos.stop")
        self._assert_killed(skill)
        self.assertEqual([], stops)

    def test_abort_execution_forwards_one_speech_stop_with_context(self):
        ctx = {"session": SessionManager.get().serialize(),
               "source": "hub", "destination": ["skills"]}
        skill, kill, stops = _run("mycroft.skills.abort_execution", context=ctx)
        self._assert_killed(skill)
        self.assertEqual(["mycroft.audio.speech.stop"],
                         [m.msg_type for m in stops])
        self.assertEqual(kill.context["session"]["session_id"],
                         stops[0].context["session"]["session_id"])
        self.assertEqual(SessionManager.get().session_id,
                         stops[0].context["session"]["session_id"])
        self.assertEqual("hub", stops[0].context["source"])
        self.assertEqual(["skills"], stops[0].context["destination"])

    def test_stop_tts_false_sends_nothing(self):
        for topic in (f"{SKILL_ID}.stop", "ovos.stop",
                      "mycroft.skills.abort_execution"):
            skill, _, stops = _run(topic, stop_tts=False)
            self._assert_killed(skill)
            self.assertEqual([], stops, topic)

    def test_finished_handler_sends_nothing_and_leaves_no_listener(self):
        skill = _Skill()
        done = threading.Event()

        @killable_intent()
        def quick(skill_, message):
            done.set()

        thread = quick(skill, Message("intent"))
        self.assertTrue(done.wait(5))
        thread.join(5)
        seen = []
        skill.bus.on("message", lambda raw: seen.append(Message.deserialize(raw)))
        for topic in (f"{SKILL_ID}.stop", "ovos.stop",
                      "mycroft.skills.abort_execution"):
            skill.bus.emit(Message(topic))
        self.assertEqual([], skill.speech_stops(seen))
        self.assertFalse(skill.stop_called.is_set())
        self.assertEqual([], skill.bus.ee.listeners("ovos.audio.stop"))


if __name__ == "__main__":
    unittest.main()
