"""register_template stores the canonical key that the lookups use."""
import unittest
from unittest.mock import MagicMock

from ovos_workshop.intents import IntentServiceInterface


class TestTemplateKey(unittest.TestCase):
    def test_suffixed_name_is_found_and_removable(self):
        iface = IntentServiceInterface(MagicMock())
        iface.register_template("t.intent", ["hello"], "en-US")
        self.assertEqual(iface.intent_names, ["t"])
        self.assertIsNotNone(iface.get_intent("t.intent"))
        iface.remove_intent("t.intent")
        self.assertEqual([n for n, _ in iface.registered_intents], [])
        self.assertEqual([n for n, _ in iface.detached_intents], ["t"])
        self.assertTrue(iface.intent_is_detached("t.intent"))

    def test_suffixed_and_bare_registrations_replace_each_other(self):
        iface = IntentServiceInterface(MagicMock())
        iface.register_template("t.intent", ["hello"], "en-US")
        iface.register_template("t", ["hello there"], "en-US")
        self.assertEqual(iface.intent_names, ["t"])


if __name__ == "__main__":
    unittest.main()
