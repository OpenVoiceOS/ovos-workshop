"""An OCP search handler that raises does not silence the other handlers of the skill."""
import os
import tempfile
import unittest
from unittest.mock import patch

from ovos_bus_client.message import Message
from ovos_utils.fakebus import FakeBus
from ovos_utils.ocp import MediaType

from ovos_workshop.decorators.ocp import ocp_search
from ovos_workshop.skills.common_play import LOG, OVOSCommonPlaybackSkill


class _RaisesThenWorks(OVOSCommonPlaybackSkill):
    @ocp_search()
    def a_broken(self, phrase, media_type):
        raise ConnectionError("site is down")

    @ocp_search()
    def b_works(self, phrase):
        return [{"uri": "http://good"}]


class _GeneratorRaises(OVOSCommonPlaybackSkill):
    @ocp_search()
    def a_broken(self, phrase, media_type):
        yield {"uri": "http://first"}
        raise ConnectionError("site is down")

    @ocp_search()
    def b_works(self, phrase):
        yield {"uri": "http://good"}


class _OnlyRaises(OVOSCommonPlaybackSkill):
    @ocp_search()
    def broken(self, phrase, media_type):
        raise ConnectionError("site is down")


class TestSearchHandlerError(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        env = patch.dict(os.environ, {"XDG_CONFIG_HOME": tmp.name, "XDG_CACHE_HOME": tmp.name,
                                      "XDG_DATA_HOME": tmp.name, "XDG_STATE_HOME": tmp.name})
        env.start()
        self.addCleanup(env.stop)

    def _search(self, skill_class):
        """Return the results, the last ``searching`` value and the number of end messages."""
        bus = FakeBus()
        skill = skill_class(bus=bus, skill_id="test.search", supported_media=[MediaType.RADIO])
        self.addCleanup(skill.default_shutdown)
        skill._search_handlers.sort(key=lambda h: h.__name__)  # registered in random order
        responses, ends = [], []
        bus.on("ovos.common_play.query.response", lambda m: responses.append(m.data))
        bus.on("ovos.common_play.skill.search_end", lambda m: ends.append(m.data["skill_id"]))
        with patch.object(LOG, "exception") as log:
            bus.emit(Message("ovos.common_play.query",
                             {"phrase": "jazz", "question_type": MediaType.RADIO}))
        self.assertEqual(ends, ["test.search"])
        self.assertIs(responses[-1]["searching"], False)
        self.assertEqual(log.call_count, 1)
        return [r["uri"] for data in responses for r in data.get("results", [])]

    def test_other_handler_still_runs(self):
        self.assertEqual(self._search(_RaisesThenWorks), ["http://good"])

    def test_generator_that_raises_after_its_first_result(self):
        self.assertEqual(self._search(_GeneratorRaises), ["http://first", "http://good"])

    def test_only_handler_raises(self):
        self.assertEqual(self._search(_OnlyRaises), [])


if __name__ == "__main__":
    unittest.main()
