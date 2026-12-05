"""The converse_handler decorator makes the marked method the skill's converse (#756)."""
import unittest
from unittest.mock import patch

from ovos_utils.fakebus import FakeBus

from ovos_workshop.decorators import converse_handler
from ovos_workshop.skills.converse import ConversationalSkill
from test.unittests.test_converse_game_passive import ConverseCase


class Decorated(ConversationalSkill):
    def __init__(self, *args, **kwargs):
        self.calls = []
        super().__init__(*args, **kwargs)

    def can_converse(self, message):
        return True

    @converse_handler
    def my_converse(self, message):
        self.calls.append(message.data["utterances"])
        return True


class Doubled(Decorated):
    @converse_handler
    def second(self, message):
        self.calls.append("second")
        return False


class NoCanConverse(ConversationalSkill):
    @converse_handler
    def my_converse(self, message):
        return True


class Picky(Decorated):
    def can_converse(self, message):
        return False


class TestConverseHandler(ConverseCase):
    cls = Decorated
    skill_id = "decorated.test"

    def test_marked_method_is_converse(self):
        self.assertEqual(self.skill.converse, self.skill.my_converse)

    def test_ping_accepts(self):
        self.assertEqual(self.ping(), [{"skill_id": self.skill_id, "can_handle": True}])

    def test_request_calls_marked_method_once(self):
        self.assertEqual(self.request(), [{"skill_id": self.skill_id, "result": True}])
        self.assertEqual(self.skill.calls, [["go north"]])


class TestNoCanConverse(ConverseCase):
    cls = NoCanConverse
    skill_id = "nocan.test"

    def test_declines_at_once(self):
        self.assertEqual(self.ping(), [{"skill_id": self.skill_id, "can_handle": False}])
        self.assertEqual(self.broadcast_ping(), [{"skill_id": self.skill_id, "result": False}])


class TestNoSpuriousDuplicateError(ConverseCase):
    cls = Decorated
    skill_id = "decorated.test"

    def test_one_marked_method_logs_no_error_in_any_order(self):
        names = [n for n in dir(self.skill) if not n.startswith("__")]
        for order in (names, names[::-1], sorted(names), sorted(names, reverse=True)):
            self.skill._converse_handler = None
            with patch("ovos_workshop.skills.converse.get_non_properties", return_value=order), \
                    patch.object(self.skill.log, "error") as error:
                self.skill._register_decorated()
            error.assert_not_called()
            self.assertEqual(self.skill.converse, self.skill.my_converse)


class TestDuplicateHandler(ConverseCase):
    cls = Doubled
    skill_id = "doubled.test"

    def test_one_handler_wins(self):
        # which one wins follows set order; exactly one runs
        self.assertEqual(len(self.request()), 1)
        self.assertEqual(len(self.skill.calls), 1)


class TestOwnCanConverse(ConverseCase):
    cls = Picky
    skill_id = "picky.test"

    def test_own_can_converse_is_kept(self):
        self.assertEqual(self.ping(), [{"skill_id": self.skill_id, "can_handle": False}])


if __name__ == "__main__":
    unittest.main()
