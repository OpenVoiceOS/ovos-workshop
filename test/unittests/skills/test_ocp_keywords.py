"""OCP keyword deregistration and CSV loading."""
import os
import re
import tempfile
import unittest
from unittest.mock import patch

from ovos_utils.fakebus import FakeBus
from ovos_utils.ocp import MediaType

from ovos_workshop.skills import common_play
from ovos_workshop.skills.common_play import OVOSCommonPlaybackSkill


class _StubNER:
    """Whole-word, case-insensitive matcher with the AhocorasickNER API."""

    def __init__(self):
        self.words = []

    def add_word(self, label, example):
        self.words.append((label, example.lower()))

    def tag(self, haystack, min_word_len=5):
        return [{"word": w, "label": label} for label, w in self.words
                if len(w) >= min_word_len
                and re.search(rf"\b{re.escape(w)}\b", haystack.lower())]


class _Skill(OVOSCommonPlaybackSkill):
    pass


class OCPKeywordTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        for var in ("XDG_CONFIG_HOME", "XDG_CACHE_HOME"):
            patcher = patch.dict(os.environ, {var: self.tmp})
            patcher.start()
            self.addCleanup(patcher.stop)
        patcher = patch.object(common_play, "AhocorasickNER", _StubNER)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.skill = self.new_skill()

    def new_skill(self):
        skill = _Skill(skill_id="test.ocp_kw", bus=FakeBus(),
                       supported_media=[MediaType.MUSIC])
        skill.config_core["lang"] = "en-US"
        skill.config_core["secondary_langs"] = ["pt-PT"]
        return skill

    def labels_matched(self, lang, utterance):
        return {e["label"] for e in self.skill.ocp_matchers[lang].tag(utterance)}

    def write_csv(self, text):
        path = os.path.join(self.tmp, "kw.csv")
        with open(path, "w", newline="") as f:
            f.write(text)
        return path


class TestDeregister(OCPKeywordTestCase):
    def setUp(self):
        super().setUp()
        self.skill.register_ocp_keyword(MediaType.MUSIC, "artist_name",
                                        ["Pink Floyd"])
        self.skill.register_ocp_keyword(MediaType.MUSIC, "album_name",
                                        ["Animals"])

    def test_deregister_removes_label_everywhere(self):
        self.skill.deregister_ocp_keyword(MediaType.MUSIC, "artist_name")
        self.assertEqual(set(self.skill._ocp_ents), {"album_name"})
        self.assertEqual(set(self.skill._ocp_ents["album_name"]), {"Animals"})
        for lang in ("en-US", "pt-PT"):
            self.assertEqual(self.labels_matched(lang, "play pink floyd animals"),
                             {"album_name"})

    def test_deregister_one_lang_keeps_the_other(self):
        self.skill.deregister_ocp_keyword(MediaType.MUSIC, "artist_name",
                                          ["pt-PT"])
        self.assertEqual(self.labels_matched("pt-PT", "play pink floyd animals"),
                         {"album_name"})
        self.assertEqual(self.labels_matched("en-US", "play pink floyd animals"),
                         {"artist_name", "album_name"})
        self.assertEqual(self.skill._ocp_ents["artist_name"], ["Pink Floyd"])

    def test_deregister_last_label_drops_the_matcher(self):
        self.skill.deregister_ocp_keyword(MediaType.MUSIC, "artist_name")
        self.skill.deregister_ocp_keyword(MediaType.MUSIC, "album_name")
        self.assertEqual(self.skill._ocp_ents, {})
        self.assertEqual(self.skill.ocp_matchers, {})

    def test_unknown_label_is_a_no_op(self):
        self.skill.deregister_ocp_keyword(MediaType.MUSIC, "never_registered")
        self.assertEqual(set(self.skill._ocp_ents), {"artist_name", "album_name"})
        self.assertEqual(self.labels_matched("en-US", "pink floyd animals"),
                         {"artist_name", "album_name"})

    def test_export_no_longer_lists_label(self):
        self.skill.deregister_ocp_keyword(MediaType.MUSIC, "artist_name")
        path = self.skill.export_ocp_keywords_csv(
            os.path.join(self.tmp, "out.csv"), lang="en-US")
        with open(path) as f:
            self.assertEqual(f.read(), "label,sample\nalbum_name,Animals")

    def test_bus_message_still_emitted(self):
        got = []
        self.skill.bus.on("ovos.common_play.deregister_keyword", got.append)
        self.skill.deregister_ocp_keyword(MediaType.MUSIC, "artist_name")
        self.assertEqual(len(got), 1)



if __name__ == "__main__":
    unittest.main()
