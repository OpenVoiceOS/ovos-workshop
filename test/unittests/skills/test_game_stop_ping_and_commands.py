"""A game skill answers the stop ping, and runs each game command once."""
from unittest.mock import patch

import pytest
from ovos_bus_client.message import Message
from ovos_bus_client.session import Session, SessionManager
from ovos_utils.fakebus import FakeBus

from ovos_workshop.skills.game_skill import ConversationalGameSkill

SKILL = "game.test"


class Game(ConversationalGameSkill):
    def __init__(self, *args, **kwargs):
        self.commands = []
        super().__init__(*args, skill_voc_filename="game", **kwargs)

    def on_play_game(self):
        pass

    def on_stop_game(self):
        pass

    def on_game_command(self, utterance, lang):
        self.commands.append((SessionManager.get().session_id, utterance))


def message(topic, session="kitchen", **data):
    return Message(topic, data, {"session": Session(session).serialize()})


@pytest.fixture
def game():
    skill = Game(skill_id=SKILL, bus=FakeBus())
    yield skill
    skill.default_shutdown()


@pytest.mark.parametrize("ping", ["ovos.stop.ping", f"{SKILL}.stop.ping"])
def test_the_stop_ping_is_answered(game, ping):
    pongs = []
    game.bus.on("ovos.stop.pong", lambda m: pongs.append(m.data))

    def ask(*verbs):
        for verb in verbs:
            game.bus.emit(message(f"ovos.common_play.{SKILL}.{verb}"))
        pongs.clear()
        game.bus.emit(message(ping))
        return pongs

    assert ask() == [{"skill_id": SKILL, "can_handle": False}]
    assert ask("play") == [{"skill_id": SKILL, "can_handle": True}]
    assert ask("pause") == [{"skill_id": SKILL, "can_handle": True}]
    assert ask("stop") == [{"skill_id": SKILL, "can_handle": False}]


def test_two_commands_at_one_moment_each_run_once(game):
    """Both utterances arrive before the bus delivers the first command."""
    deliver, waiting = game.bus.emit, []
    with patch.object(game.bus, "emit", waiting.append):
        for session, utterance in (("kitchen", "go north"), ("office", "open door")):
            assert game.converse(message("converse", session, utterances=[utterance], lang="en-US"))
    for command in waiting:
        deliver(command)
    assert game.commands == [("kitchen", "go north"), ("office", "open door")]


def test_one_command_after_another(game):
    for utterance in ("go north", "go south"):
        game.converse(message("converse", utterances=[utterance], lang="en-US"))
    assert game.commands == [("kitchen", "go north"), ("kitchen", "go south")]
