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

    def fit(self):
        pass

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
        patcher = patch.dict(skill.config_core, {"lang": "en-US",
                                                 "secondary_langs": ["pt-PT"]})
        patcher.start()
        self.addCleanup(patcher.stop)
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

    def test_lang_tag_is_normalised(self):
        self.skill.deregister_ocp_keyword(MediaType.MUSIC, "artist_name",
                                          ["en-us"])
        self.assertEqual(self.labels_matched("en-US", "pink floyd animals"),
                         {"album_name"})
        self.assertEqual(self.labels_matched("pt-PT", "pink floyd animals"),
                         {"artist_name", "album_name"})

    def test_matcher_is_swapped_in_whole(self):
        old = self.skill.ocp_matchers["en-US"]
        seen = []
        real_add = _StubNER.add_word

        def spy(matcher, label, example):
            seen.append(self.skill.ocp_matchers["en-US"] is old)
            real_add(matcher, label, example)

        with patch.object(_StubNER, "add_word", spy):
            self.skill.deregister_ocp_keyword(MediaType.MUSIC, "artist_name",
                                              ["en-US"])
        self.assertEqual(seen, [True])
        self.assertIsNot(self.skill.ocp_matchers["en-US"], old)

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


HARD_LINES = [
    'game_name,I Said "Stop," Then Left',
    'game_name,Second Game',
    'game_name,Third Game',
]


class TestLoadCsv(OCPKeywordTestCase):
    def loaded(self, text, lang=None):
        self.skill.load_ocp_keyword_from_csv(self.write_csv(text), lang)
        return {k: sorted(v) for k, v in self.skill._ocp_ents.items()}

    def test_quotes_are_kept_verbatim(self):
        self.assertEqual(self.loaded('label,sample\nartist,"Pink Floyd"\n'),
                         {"artist": ['"Pink Floyd"']})
        self.assertEqual(self.loaded('label,sample\nx,"B"orderless\n'),
                         {"artist": ['"Pink Floyd"'], "x": ['"B"orderless']})

    def test_comma_then_quote_does_not_swallow_next_rows(self):
        self.assertEqual(
            self.loaded("label,sample\n" + "\n".join(HARD_LINES) + "\n"),
            {"game_name": sorted(["I Said \"Stop,\" Then Left",
                                  "Second Game", "Third Game"])})

    def test_first_comma_split_keeps_later_commas(self):
        self.assertEqual(self.loaded("label,sample\nartist,Hegel, Georg\n"),
                         {"artist": ["Hegel, Georg"]})

    def test_blank_lines(self):
        self.assertEqual(
            self.loaded("label,sample\n\nartist,Pink Floyd\n  \n\nalbum,Animals\n"),
            {"artist": ["Pink Floyd"], "album": ["Animals"]})

    def test_malformed_line_is_skipped_with_one_warning(self):
        path = self.write_csv("label,sample\nartist,Pink Floyd\nnocomma\n"
                              "album,Animals\n")
        with patch.object(common_play.LOG, "warning") as warn:
            self.skill.load_ocp_keyword_from_csv(path)
        self.assertEqual(set(self.skill._ocp_ents), {"artist", "album"})
        warn.assert_called_once()
        self.assertIn(path, warn.call_args[0][0])
        self.assertIn("line 3", warn.call_args[0][0])

    def test_lang_argument_limits_registration(self):
        self.loaded("label,sample\nartist,Pink Floyd\n", lang="pt-PT")
        self.assertEqual(list(self.skill.ocp_matchers), ["pt-PT"])

    def test_round_trip(self):
        samples = [f"Artist number {i}" for i in range(19)] + [
            'I Said "Stop," Then Left', '"Weird Al" Yankovic']
        self.assertGreaterEqual(len(samples), 21)
        self.skill.register_ocp_keyword(MediaType.MUSIC, "artist", samples)
        path = self.skill.export_ocp_keywords_csv(
            os.path.join(self.tmp, "rt.csv"), lang="en-US")
        fresh = self.new_skill()
        fresh.load_ocp_keyword_from_csv(path)
        self.assertEqual(sorted(fresh._ocp_ents["artist"]), sorted(set(samples)))

    def test_hard_shapes_equal_first_comma_split(self):
        rows = [
            'film,Mr. Vale, "Quiet" Hours',
            'film,"Quiet Hours", Mr. Vale',
            'film,"Leading quote title',
            'film,"Fully Quoted Title"',
            'film,Unbalanced "quote here',
            'film,One, two, three, four',
            'film,The "Odd" Sequel',
            'film,',
            'film,Trailing spaces   ',
            'film,"A","B","C"',
            'film,Ends with a quote"',
            'film,He said "Stop," then left',
        ]
        text = "label,sample\n" + "\n".join(rows) + "\n"
        pairs = []
        with patch.object(self.skill, "_register_ocp_ner",
                          lambda label, samples, lang=None:
                          pairs.extend((label, v) for v in samples)):
            self.skill.load_ocp_keyword_from_csv(self.write_csv(text))
        self.assertEqual(len(pairs), len(rows))
        self.assertEqual(pairs, [tuple(r.split(",", 1)) for r in rows])


if __name__ == "__main__":
    unittest.main()
