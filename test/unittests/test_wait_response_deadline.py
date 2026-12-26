# Copyright 2026 OpenVoiceOS
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""get_response() waits in the calling thread, on an Event per session.

The listening windows are the deadline: with no answer, get_response() returns
None after them (OpenVoiceOS/ovos-skill-alerts#138 "Update 3" shows a caller
that blocked with no end). An answer that arrives after its question is never
given to the next one, stop and abort_question end the wait of their own
session only, and each way out of get_response() closes the response window.
"""
import itertools
import threading
import time
import unittest
from unittest import mock

import pytest
from ovos_bus_client.message import Message
from ovos_bus_client.session import Session
from ovos_utils.fakebus import FakeBus

from ovos_workshop.skills.ovos import OVOSSkill

SKILL_ID = "test.wait.response.deadline"


def _ctx(sid):
    return {"session": Session(sid).serialize(), "skill_id": SKILL_ID}


class TestWaitResponseDeadline(unittest.TestCase):

    def setUp(self):
        self.bus = FakeBus()
        self.skill = OVOSSkill(bus=self.bus, skill_id=SKILL_ID)
        # small timeout so the tests run fast: the listening window
        self.skill.config_core = {"skills": {"get_response_timeout": 0.2}}
        self.skill.speak = lambda *a, **k: None

    def _ask(self, sid="s1", **kwargs):
        """get_response() in a thread of its own, as an intent handler would."""
        out = {}
        msg = Message("test.trigger", {}, _ctx(sid))
        t = threading.Thread(target=lambda: out.setdefault(
            "answer", self.skill.get_response(message=msg, **kwargs)), daemon=True)
        waiting = threading.Event()
        self.bus.once(f"{SKILL_ID}.get_response.waiting", lambda m: waiting.set())
        t.start()
        self.assertTrue(waiting.wait(5), "get_response never started to wait")
        return t, out

    def _answer(self, utterance, sid="s1"):
        self.bus.emit(Message(f"{SKILL_ID}.converse.get_response",
                              {"utterances": [utterance], "lang": "en-US"}, _ctx(sid)))

    @pytest.mark.timeout(30)
    def test_no_answer_returns_none_after_the_listening_windows(self):
        """Nobody answers: None after the windows, not an unbounded hang."""
        start = time.time()
        ans = self.skill.get_response(message=Message("t", {}, _ctx("s1")), num_retries=2)
        elapsed = time.time() - start
        self.assertIsNone(ans, "get_response's documented 'no response' outcome is None")
        self.assertLess(elapsed, 5, "get_response blocked far longer than its windows allow")

    @pytest.mark.timeout(30)
    def test_no_background_thread(self):
        before = set(threading.enumerate())
        t, out = self._ask(num_retries=0)
        started = set(threading.enumerate()) - before - {t}
        self._answer("hello")
        t.join(5)
        self.assertEqual(out["answer"], "hello")
        self.assertEqual(started, set(), "get_response must not start a thread of its own")

    @pytest.mark.timeout(30)
    def test_no_state_is_left_after_the_return(self):
        for sid in ("s1", "s2"):
            t, out = self._ask(sid, num_retries=0)
            self._answer("hello", sid)
            t.join(5)
            self.assertEqual(out["answer"], "hello")
        self.assertEqual(self.skill._OVOSSkill__responses, {})
        self.assertEqual(self.skill._OVOSSkill__response_events, {})

    @pytest.mark.timeout(30)
    def test_a_validator_that_raises_closes_the_response_window(self):
        def validator(utterance):
            raise ValueError(utterance)

        disabled, raised = [], []
        self.bus.on("skill.converse.get_response.disable", disabled.append)
        msg = Message("test.trigger", {}, _ctx("s1"))

        def ask():
            try:
                self.skill.get_response(message=msg, validator=validator, num_retries=0)
            except ValueError as e:
                raised.append(str(e))

        waiting = threading.Event()
        self.bus.once(f"{SKILL_ID}.get_response.waiting", lambda m: waiting.set())
        t = threading.Thread(target=ask, daemon=True)
        t.start()
        self.assertTrue(waiting.wait(5))
        self._answer("my answer")
        t.join(5)
        self.assertEqual(raised, ["my answer"])
        self.assertEqual(len(disabled), 1)
        self.assertEqual(disabled[0].data, {"skill_id": SKILL_ID})
        self.assertIsNone(disabled[0].context["session"].get("response_mode"))
        self.assertEqual(self.skill._OVOSSkill__responses, {})

    @pytest.mark.timeout(30)
    def test_a_late_answer_is_not_given_to_the_next_question(self):
        t, out = self._ask(num_retries=0)
        self._answer("c")
        t.join(5)
        self.assertEqual(out["answer"], "c")
        self._answer("c")                       # repeated / late: no question waits
        t, out = self._ask(num_retries=0)
        time.sleep(0.05)
        self.assertTrue(t.is_alive(), "the new question must wait for its own answer")
        self._answer("a")
        t.join(5)
        self.assertEqual(out["answer"], "a")

    @pytest.mark.timeout(30)
    def test_abort_question_ends_the_wait_of_its_session_only(self):
        t1, out1 = self._ask("s1", num_retries=50)
        t2, out2 = self._ask("s2", num_retries=50)
        killed = []
        self.bus.on(f"{SKILL_ID}.get_response.killed", killed.append)
        self.bus.emit(Message("mycroft.skills.abort_question", {"skill_id": SKILL_ID}, _ctx("s1")))
        t1.join(5)
        self.assertFalse(t1.is_alive())
        self.assertIsNone(out1["answer"])
        self.assertTrue(t2.is_alive(), "another session's question goes on")
        self.assertEqual(len(killed), 1)
        self._answer("yes", "s2")
        t2.join(5)
        self.assertEqual(out2["answer"], "yes")

    @pytest.mark.timeout(30)
    def test_abort_question_for_another_skill_is_ignored(self):
        t, out = self._ask(num_retries=50)
        self.bus.emit(Message("mycroft.skills.abort_question", {"skill_id": "other.skill"}, _ctx("s1")))
        time.sleep(0.1)
        self.assertTrue(t.is_alive())
        self._answer("ok")
        t.join(5)
        self.assertEqual(out["answer"], "ok")

    @pytest.mark.timeout(30)
    def test_stop_ends_the_wait(self):
        for topic in (f"{SKILL_ID}.stop", "ovos.stop"):
            t, out = self._ask(num_retries=50)
            self.bus.emit(Message(topic, {}, _ctx("s1")))
            t.join(5)
            self.assertFalse(t.is_alive(), topic)
            self.assertIsNone(out["answer"], topic)

    @pytest.mark.timeout(30)
    def test_a_stop_while_the_question_is_spoken_ends_it(self):
        spoken, gate = threading.Event(), threading.Event()
        self.skill.speak_dialog = lambda *a, **k: (spoken.set(), gate.wait(5))
        out = {}
        msg = Message("test.trigger", {}, _ctx("s1"))
        t = threading.Thread(target=lambda: out.setdefault(
            "answer", self.skill.get_response("a question", message=msg, num_retries=50)), daemon=True)
        t.start()
        self.assertTrue(spoken.wait(5))
        self.bus.emit(Message("ovos.stop", {}, _ctx("s1")))
        gate.set()
        t.join(2)
        self.assertFalse(t.is_alive(), "the stop was lost")
        self.assertIsNone(out["answer"])

    @pytest.mark.timeout(30)
    def test_no_answer_with_the_default_retries_listens_two_times(self):
        listens = []
        self.bus.on("mycroft.mic.listen", listens.append)
        t, out = self._ask()  # num_retries=-1
        t.join(5)
        self.assertFalse(t.is_alive(), "get_response did not give up")
        self.assertIsNone(out["answer"])
        self.assertEqual(len(listens), 2)

    @pytest.mark.timeout(30)
    def test_invalid_answer_reprompts_then_valid_answer_returns(self):
        said = []
        self.skill.speak = lambda utt, *a, **k: said.append(utt)
        t, out = self._ask(num_retries=50, validator=lambda u: u.isdigit(),
                           on_fail=lambda u: "a number please")
        self._answer("seven")
        for _ in range(200):
            if said and self.skill._OVOSSkill__responses.get("s1") == []:
                break
            time.sleep(0.01)
        self._answer("7")
        t.join(5)
        self.assertEqual(said, ["a number please"])
        self.assertEqual(out["answer"], "7")


class TestResponseWindowPerPrompt(unittest.TestCase):
    """Each prompt of one get_response() call opens its own response window
    (OVOS-CONVERSE-1 section 5.2), and the re-prompt carries it."""

    def setUp(self):
        self.bus = FakeBus()
        self.skill = OVOSSkill(bus=self.bus, skill_id=SKILL_ID)
        self.skill.config_core = {"skills": {"get_response_timeout": 0.3}}
        self.enables, self.disables, self.prompts = [], [], []
        self.bus.on("skill.converse.get_response.enable", self.enables.append)
        self.bus.on("skill.converse.get_response.disable", self.disables.append)
        self.bus.on("speak", self.prompts.append)
        self.bus.on("mycroft.mic.listen", self.prompts.append)

    def _expires_at(self, msg):
        mode = msg.context["session"]["response_mode"]
        self.assertEqual(mode["skill_id"], SKILL_ID)
        return mode["expires_at"]

    def _ask(self, **kwargs):
        out = {}
        msg = Message("test.trigger", {}, _ctx("s1"))
        t = threading.Thread(target=lambda: out.setdefault(
            "answer", self.skill.get_response(message=msg, **kwargs)), daemon=True)
        waiting = threading.Event()
        self.bus.once(f"{SKILL_ID}.get_response.waiting", lambda m: waiting.set())
        t.start()
        self.assertTrue(waiting.wait(5))
        return t, out

    def _answer(self, utterance):
        self.bus.emit(Message(f"{SKILL_ID}.converse.get_response",
                              {"utterances": [utterance], "lang": "en-US"}, _ctx("s1")))

    def _wait_for_prompts(self, count):
        for _ in range(250):
            if len(self.prompts) >= count and \
                    self.skill._OVOSSkill__responses.get("s1") == []:
                return
            time.sleep(0.01)
        self.fail(f"expected {count} prompts, saw {len(self.prompts)}")

    @pytest.mark.timeout(30)
    def test_rejected_answer_reprompts_in_a_fresh_window(self):
        clock = itertools.count(1000, 100)
        fake_time = mock.Mock(time=lambda: next(clock))
        with mock.patch("ovos_bus_client.session.time", fake_time):
            t, out = self._ask(dialog="first prompt", num_retries=50,
                               validator=lambda u: u.isdigit(),
                               on_fail=lambda u: "a number please")
            self._answer("seven")
            self._wait_for_prompts(2)
            self._answer("7")
            t.join(5)
        self.assertEqual(out["answer"], "7")
        self.assertEqual([m.data["utterance"] for m in self.prompts],
                         ["first prompt", "a number please"])
        self.assertEqual(len(self.enables), 2)
        self.assertEqual(len(self.disables), 1)
        self.assertEqual([self._expires_at(m) for m in self.prompts],
                         [self._expires_at(m) for m in self.enables])
        first, second = (self._expires_at(m) for m in self.enables)
        self.assertGreater(second - first, 0)

    @pytest.mark.timeout(30)
    def test_silent_window_reprompts_in_a_fresh_window(self):
        clock = itertools.count(1000, 100)
        fake_time = mock.Mock(time=lambda: next(clock))
        with mock.patch("ovos_bus_client.session.time", fake_time):
            t, out = self._ask()
            self._wait_for_prompts(2)
            self._answer("hello")
            t.join(5)
        self.assertEqual(out["answer"], "hello")
        self.assertEqual([m.msg_type for m in self.prompts],
                         ["mycroft.mic.listen", "mycroft.mic.listen"])
        self.assertEqual(len(self.enables), 2)
        self.assertEqual(len(self.disables), 1)
        self.assertEqual([self._expires_at(m) for m in self.prompts],
                         [self._expires_at(m) for m in self.enables])
        self.assertLess(*(self._expires_at(m) for m in self.enables))

    @pytest.mark.timeout(30)
    def test_one_prompt_opens_and_closes_one_window(self):
        t, out = self._ask(dialog="only prompt")
        self._answer("hello")
        t.join(5)
        self.assertEqual(out["answer"], "hello")
        self.assertEqual(len(self.enables), 1)
        self.assertEqual(len(self.disables), 1)


if __name__ == "__main__":
    unittest.main()
