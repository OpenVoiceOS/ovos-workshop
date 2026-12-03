"""The fallback `.response` message carries `error` only when the handler raised."""
import threading
import unittest

from ovos_bus_client.message import Message
from ovos_utils.fakebus import FakeBus

from ovos_workshop.skills.fallback import FallbackSkill


class HandlerSkill(FallbackSkill):
    def __init__(self, handler, **kwargs):
        self._test_handler = handler
        super().__init__(**kwargs)

    def initialize(self):
        self.register_fallback(self._test_handler, 10)

    def can_answer(self, utterances, lang):
        return True


def raises(message):
    raise ValueError("boom")


def returns_false(message):
    return False


def returns_none(message):
    return None


def returns_true(message):
    return True


class TestFallbackResponseError(unittest.TestCase):
    def _response(self, handler):
        bus = FakeBus()
        responses = []
        answered = threading.Event()

        def on_response(message):
            responses.append(message)
            answered.set()

        bus.on("ovos.skills.fallback.fb.test.response", on_response)
        skill = HandlerSkill(handler, skill_id="fb.test", bus=bus)
        try:
            bus.emit(Message("ovos.skills.fallback.fb.test.request",
                             {"utterances": ["hello"], "lang": "en-US"}))
            # the request handler is a killable event: it runs in its own thread
            self.assertTrue(answered.wait(10), "no fallback response")
        finally:
            skill.default_shutdown()
        self.assertEqual(len(responses), 1)
        return responses[0].data

    def test_raising_handler_sets_error(self):
        self.assertEqual(self._response(raises),
                         {"result": False, "fallback_handler": "raises",
                          "error": "ValueError('boom')"})

    def test_false_return_has_no_error(self):
        self.assertEqual(self._response(returns_false),
                         {"result": False, "fallback_handler": "returns_false"})

    def test_none_return_has_no_error(self):
        self.assertEqual(self._response(returns_none),
                         {"result": False, "fallback_handler": "returns_none"})

    def test_true_return_unchanged(self):
        self.assertEqual(self._response(returns_true),
                         {"result": True, "fallback_handler": "returns_true"})
