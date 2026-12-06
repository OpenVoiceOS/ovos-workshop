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

Field evidence for the deadline: OpenVoiceOS/ovos-skill-alerts#138 "Update 3"
captured a live py-spy stack showing `ask_yesno -> get_response ->
_wait_response` blocked forever in `while not ans: time.sleep(0.1)` because
the killable background thread (`_real_wait_response`) never populated
`__validated_responses` for the session. There is no background thread any
more: the listening windows themselves are the deadline.

The other tests cover what the background thread got wrong: an answer that
arrives after its question must never be handed to the next one, and stop /
abort_question must end the wait of their own session only.
"""
import threading
import time
import unittest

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
        t.start()
        for _ in range(200):  # until it waits
            if self.skill._OVOSSkill__responses.get(sid) == []:
                break
            time.sleep(0.01)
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


if __name__ == "__main__":
    unittest.main()
