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
"""Tests for trivially small modules: passive.py, layers.py, fallback_handler.py."""
import sys
import unittest
import warnings
from unittest.mock import patch

import pytest

PASSIVE_WARNING_FILTER = "ignore:.*PassiveSkill is deprecated:DeprecationWarning"


class TestPassiveSkillImport(unittest.TestCase):
    """Tests for ovos_workshop/skills/passive.py."""

    @pytest.mark.filterwarnings(PASSIVE_WARNING_FILTER)
    def test_passive_skill_importable(self) -> None:
        from ovos_workshop.skills.passive import PassiveSkill
        self.assertIsNotNone(PassiveSkill)

    @pytest.mark.filterwarnings(PASSIVE_WARNING_FILTER)
    def test_passive_skill_instantiation(self) -> None:
        from ovos_workshop.skills.passive import PassiveSkill
        from ovos_utils.fakebus import FakeBus
        skill = PassiveSkill(bus=FakeBus(), skill_id="test.passive")
        self.assertIsNotNone(skill)

    @pytest.mark.filterwarnings(PASSIVE_WARNING_FILTER)
    def test_handle_utterance_no_op(self) -> None:
        from ovos_workshop.skills.passive import PassiveSkill
        from ovos_utils.fakebus import FakeBus
        skill = PassiveSkill(bus=FakeBus(), skill_id="test.passive2")
        # Default implementation returns None (no-op)
        result = skill.handle_utterance(["hello"], lang="en-us")
        self.assertIsNone(result)

    @pytest.mark.filterwarnings(PASSIVE_WARNING_FILTER)
    def test_converse_returns_false(self) -> None:
        from ovos_workshop.skills.passive import PassiveSkill
        from ovos_utils.fakebus import FakeBus
        skill = PassiveSkill(bus=FakeBus(), skill_id="test.passive3")
        result = skill.converse(["hello"], lang="en-us")
        self.assertFalse(result)

    def test_construction_logs_deprecation_once(self) -> None:
        from ovos_workshop.skills.passive import PassiveSkill
        from ovos_utils.fakebus import FakeBus
        from ovos_workshop.version import VERSION_MAJOR

        class Listener(PassiveSkill):
            pass

        with patch("ovos_workshop.skills.passive.log_deprecation") as log_dep, \
                self.assertWarns(DeprecationWarning) as caught:
            Listener(bus=FakeBus(), skill_id="test.passive4")
        log_dep.assert_called_once()
        msg, version = log_dep.call_args.args
        self.assertIn("PassiveSkill is deprecated", msg)
        self.assertIn("OVOS-TRANSFORM-1", msg)
        self.assertIn("Listener", msg)
        self.assertEqual(version, f"{VERSION_MAJOR + 1}.0.0")
        self.assertIn("PassiveSkill is deprecated", str(caught.warning))

    def test_other_skill_does_not_warn_about_passive(self) -> None:
        from ovos_workshop.skills.active import ActiveSkill
        from ovos_utils.fakebus import FakeBus
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            ActiveSkill(bus=FakeBus(), skill_id="test.active")
        self.assertFalse([w for w in caught if "PassiveSkill" in str(w.message)])

class TestSkillsLayersDeprecatedImport(unittest.TestCase):
    """Tests for ovos_workshop/skills/layers.py (deprecated re-export)."""

    def test_import_raises_deprecation_warning(self) -> None:
        # the warning fires on the first import only: import it afresh
        with patch.dict(sys.modules), \
                warnings.catch_warnings(record=True) as caught:
            sys.modules.pop("ovos_workshop.skills.layers", None)
            warnings.simplefilter("always")
            import ovos_workshop.skills.layers  # noqa: F401
            self.assertTrue(
                any(issubclass(w.category, DeprecationWarning) for w in caught),
                "Expected DeprecationWarning when importing ovos_workshop.skills.layers",
            )

    def test_intent_layers_available(self) -> None:
        from ovos_workshop.skills.layers import IntentLayers
        self.assertIsNotNone(IntentLayers)


class TestFallbackHandlerDecorator(unittest.TestCase):
    """Tests for ovos_workshop/decorators/fallback_handler.py."""

    def test_fallback_handler_importable(self) -> None:
        from ovos_workshop.decorators.fallback_handler import fallback_handler
        self.assertIsNotNone(fallback_handler)

    def test_fallback_handler_sets_priority(self) -> None:
        from ovos_workshop.decorators.fallback_handler import fallback_handler

        @fallback_handler(priority=80)
        def my_fallback():
            pass

        self.assertEqual(my_fallback.fallback_priority, 80)

    def test_fallback_handler_default_priority(self) -> None:
        from ovos_workshop.decorators.fallback_handler import fallback_handler

        @fallback_handler()
        def my_fallback():
            pass

        self.assertEqual(my_fallback.fallback_priority, 50)

    def test_fallback_handler_preserves_existing_priority(self) -> None:
        """If fallback_priority already set, don't overwrite it."""
        from ovos_workshop.decorators.fallback_handler import fallback_handler

        def my_fallback():
            pass

        my_fallback.fallback_priority = 30

        decorated = fallback_handler(priority=70)(my_fallback)
        # Original priority was already set, so decorator should not overwrite
        self.assertEqual(decorated.fallback_priority, 30)


if __name__ == "__main__":
    unittest.main()
