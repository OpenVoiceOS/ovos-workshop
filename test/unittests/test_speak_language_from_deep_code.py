"""speak_dialog in the language of the message, from any call depth."""
import os
import tempfile
import unittest

from ovos_bus_client import Message
from ovos_bus_client.session import Session
from ovos_utils.fakebus import FakeBus

from ovos_workshop.skills.ovos import OVOSSkill


class Greeter(OVOSSkill):
    def initialize(self):
        self.helpers = 0
        self.add_event("greeter.greet", self.handle_greet)

    def helper(self, remaining):
        if remaining:
            self.helper(remaining - 1)
        else:
            self.speak_dialog("hello")

    def handle_greet(self, message):
        self.helper(self.helpers)


class TestSpeakLanguage(unittest.TestCase):
    def setUp(self):
        res = tempfile.TemporaryDirectory()
        self.addCleanup(res.cleanup)
        for lang, text in (("en-us", "hello"), ("da-dk", "goddag")):
            os.makedirs(os.path.join(res.name, "locale", lang))
            with open(os.path.join(res.name, "locale", lang, "hello.dialog"),
                      "w", encoding="utf-8") as f:
                f.write(text + "\n")
        self.bus = FakeBus()
        self.skill = Greeter(skill_id="greeter.test", bus=self.bus,
                             resources_dir=res.name)
        self.addCleanup(self.skill.default_shutdown)
        self.spoken = []
        self.bus.on("speak",
                    lambda m: self.spoken.append(m.data["utterance"]))

    def greet_a_danish_player(self, helpers):
        self.skill.helpers = helpers
        session = Session("dansk")
        session.lang = "da-DK"
        self.bus.emit(Message("greeter.greet", {"lang": "da-DK"},
                              {"session": session.serialize(),
                               "lang": "da-DK"}))
        self.assertEqual(self.spoken, ["goddag"])

    def test_the_handler_speaks_the_language_of_the_message(self):
        self.greet_a_danish_player(helpers=0)

    # dig_for_message() reads 10 frames, then the configured language is used
    @unittest.expectedFailure  # https://github.com/OpenVoiceOS/ovos-workshop/issues/841
    def test_a_handler_with_helpers_speaks_the_language_of_the_message(self):
        self.greet_a_danish_player(helpers=15)


if __name__ == "__main__":
    unittest.main()
