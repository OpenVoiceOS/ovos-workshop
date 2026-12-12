"""remove_voc matches vocabulary entries as literal text."""
import os
import tempfile
import unittest

from ovos_utils.fakebus import FakeBus

from ovos_workshop.skills.ovos import OVOSSkill


class TestRemoveVocLiteral(unittest.TestCase):
    def test_metacharacters_match_literally(self):
        with tempfile.TemporaryDirectory() as res:
            voc = os.path.join(res, "locale", "en-US", "vocab")
            os.makedirs(voc)
            with open(os.path.join(voc, "cpp.voc"), "w") as f:
                f.write("c++\nwhat?\n")
            skill = OVOSSkill(bus=FakeBus(), skill_id="remove.voc.test",
                              resources_dir=res)
            self.assertEqual(skill.remove_voc("I like c++ a lot", "cpp", "en-US"),
                             "I like  a lot")
            self.assertEqual(skill.remove_voc("what? no", "cpp", "en-US"),
                             " no")
            self.assertEqual(skill.remove_voc("abc++ x", "cpp", "en-US"),
                             "abc++ x")
            self.assertEqual(skill.remove_voc("what", "cpp", "en-US"), "what")


if __name__ == "__main__":
    unittest.main()
