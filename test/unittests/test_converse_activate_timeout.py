"""ConversationalSkill.activate reads the shipped key skills.converse.timeout."""
import unittest
from unittest.mock import patch

from ovos_utils.fakebus import FakeBus

from ovos_workshop.skills.converse import ConversationalSkill


class _Skill(ConversationalSkill):
    def can_converse(self, message):
        return False


class TestActivateTimeout(unittest.TestCase):
    def _activate(self, config):
        bus = FakeBus()
        sent = []
        bus.on("intent.service.skills.activate", lambda m: sent.append(m.data))
        skill = _Skill(bus=bus, skill_id="s.timeout")
        with patch("ovos_workshop.skills.converse.Configuration", return_value=config):
            skill.activate()
        return sent

    def test_configured_timeout_is_used(self):
        sent = self._activate({"skills": {"converse": {"timeout": 60}}})
        self.assertEqual(sent, [{"skill_id": "s.timeout", "timeout": 1.0}])

    def test_default_is_300_seconds(self):
        sent = self._activate({})
        self.assertEqual(sent, [{"skill_id": "s.timeout", "timeout": 5.0}])
