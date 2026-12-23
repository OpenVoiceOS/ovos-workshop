"""A game is a converse handler of the session as soon as it is played."""
import unittest

from ovos_bus_client import Message
from ovos_bus_client.session import Session
from ovos_utils.fakebus import FakeBus

from ovos_workshop.skills.game_skill import ConversationalGameSkill


class Game(ConversationalGameSkill):
    def on_play_game(self):
        pass

    def on_stop_game(self):
        pass

    def on_game_command(self, utterance, lang):
        pass


class TestActivateOnPlay(unittest.TestCase):
    def test_play_asks_for_the_converse_handler_of_its_session(self):
        bus = FakeBus()
        skill = Game(skill_voc_filename="game", skill_id="game.test", bus=bus)
        self.addCleanup(skill.default_shutdown)
        asked = []
        bus.on("intent.service.skills.activate", asked.append)

        bus.emit(Message("ovos.common_play.game.test.play",
                         context={"session": Session("a").serialize()}))

        self.assertEqual(
            [(m.data["skill_id"], m.context["skill_id"],
              m.context["session"]["session_id"]) for m in asked],
            [("game.test", "game.test", "a")])


if __name__ == "__main__":
    unittest.main()
