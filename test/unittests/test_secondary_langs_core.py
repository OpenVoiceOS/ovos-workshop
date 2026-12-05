"""secondary_langs never holds core_lang, whatever the config spelling."""
import unittest
from unittest.mock import patch

from ovos_utils.fakebus import FakeBus

from ovos_workshop.skills.ovos import OVOSSkill


class TestSecondaryLangs(unittest.TestCase):
    def setUp(self):
        self.skill = OVOSSkill(bus=FakeBus(), skill_id="t.skill")
        patcher = patch.dict(self.skill.config_core, {
            "lang": "en-US", "secondary_langs": ["en-us", "pt-PT"]})
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_core_lang_is_filtered_after_standardizing(self):
        self.assertEqual(self.skill.secondary_langs, ["pt-PT"])

    def test_no_duplicates_after_standardizing(self):
        self.skill.config_core["secondary_langs"] = [
            "pt", "pt-PT", "PT-pt", "en-us", "es-ES", "es-es"]
        self.assertEqual(self.skill.secondary_langs,
                         ["pt", "pt-PT", "es-ES"])

    def test_native_langs(self):
        self.assertEqual(sorted(self.skill.native_langs), ["en-US", "pt-PT"])


if __name__ == "__main__":
    unittest.main()
