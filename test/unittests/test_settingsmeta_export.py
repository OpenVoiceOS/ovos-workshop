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
"""A skill copies its settingsmeta next to its settings.json on settings init."""
import os
import shutil
import tempfile
import unittest
from os.path import dirname, isfile, join
from unittest.mock import patch

from ovos_utils.fakebus import FakeBus

from ovos_workshop.skills.ovos import OVOSSkill

META_JSON = '{"skillMetadata": {"sections": []}}'


class TestSettingsmetaExport(unittest.TestCase):
    skill_id = "test_settingsmeta_export.skill"

    def setUp(self) -> None:
        self.config_home = tempfile.mkdtemp()
        self.skill_root = tempfile.mkdtemp()
        xdg = patch.dict(os.environ, {"XDG_CONFIG_HOME": self.config_home})
        xdg.start()
        self.addCleanup(xdg.stop)
        self.addCleanup(shutil.rmtree, self.config_home, True)
        self.addCleanup(shutil.rmtree, self.skill_root, True)

        self.skill = OVOSSkill(bus=FakeBus(), skill_id=self.skill_id)
        self.addCleanup(self.skill.default_shutdown)
        self.skill.root_dir = self.skill_root
        self.settings_dir = dirname(self.skill.settings_path)

    def _write_source(self, name: str, content: str) -> None:
        with open(join(self.skill_root, name), "w") as f:
            f.write(content)

    def _exported(self, name: str) -> str:
        with open(join(self.settings_dir, name)) as f:
            return f.read()

    def test_json_meta_is_copied_next_to_settings(self) -> None:
        self._write_source("settingsmeta.json", META_JSON)
        self.skill._init_settings()
        self.assertEqual(self._exported("settingsmeta.json"), META_JSON)

    def test_yaml_meta_is_copied_under_its_own_name(self) -> None:
        self._write_source("settingsmeta.yaml", "skillMetadata: {}\n")
        self.skill._init_settings()
        self.assertEqual(self._exported("settingsmeta.yaml"), "skillMetadata: {}\n")
        self.assertFalse(isfile(join(self.settings_dir, "settingsmeta.json")))

    def test_no_meta_writes_nothing(self) -> None:
        self.skill._init_settings()
        self.assertEqual([f for f in os.listdir(self.settings_dir)
                          if f.startswith("settingsmeta")], [])

    def test_changed_source_overwrites_export(self) -> None:
        self._write_source("settingsmeta.json", META_JSON)
        self.skill._init_settings()
        upgraded = '{"skillMetadata": {"sections": [{"name": "new"}]}}'
        self._write_source("settingsmeta.json", upgraded)
        self.skill._init_settings()
        self.assertEqual(self._exported("settingsmeta.json"), upgraded)

    def test_unchanged_source_leaves_export_untouched(self) -> None:
        self._write_source("settingsmeta.json", META_JSON)
        self.skill._init_settings()
        exported = join(self.settings_dir, "settingsmeta.json")
        os.utime(exported, (1, 1))
        self.skill._init_settings()
        self.assertEqual(os.stat(exported).st_mtime, 1)

    def test_copy_error_logs_warning_and_settings_still_load(self) -> None:
        self._write_source("settingsmeta.json", META_JSON)
        os.makedirs(join(self.settings_dir, "settingsmeta.json"))
        with patch.object(self.skill.log, "warning") as warning:
            self.skill._init_settings()
        warning.assert_called_once()
        self.assertIsInstance(self.skill.settings, dict)
