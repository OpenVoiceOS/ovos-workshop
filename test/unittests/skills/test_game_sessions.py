"""A game skill keeps its playing and paused state for each session."""
import threading

import pytest
from ovos_bus_client.message import Message
from ovos_bus_client.session import Session, SessionManager
from ovos_utils.fakebus import FakeBus
from ovos_utils.ocp import PlayerState

from ovos_workshop.skills.game_skill import ConversationalGameSkill

SKILL = "game.test"
STATE = "ovos.common_play.player.state"
ORDERS = [("kitchen", "office"), ("office", "kitchen"),
          ("default", "kitchen"), ("kitchen", "default")]


class Game(ConversationalGameSkill):
    def __init__(self, *args, **kwargs):
        self.stopped = []
        super().__init__(*args, skill_voc_filename="game", **kwargs)

    def on_play_game(self):
        pass

    def on_stop_game(self):
        self.stopped.append(SessionManager.get().session_id)

    def on_game_command(self, utterance, lang):
        self.stop_game()


class SelfStartingGame(Game):
    """Sets the flag in its own handler, as storyforge-voice does."""

    def on_play_game(self):
        self._playing.clear()
        self._playing.set()


class Rig:
    def __init__(self, cls=Game):
        self.bus = FakeBus()
        self.skill = cls(skill_id=SKILL, bus=self.bus)
        self.states, self.closed = [], []
        self.bus.on(STATE, lambda m: self.states.append((self.session(m), m.data["state"])))
        self.bus.on("mycroft.gui.screen.close", lambda m: self.closed.append(self.session(m)))

    @staticmethod
    def session(message):
        return message.context["session"]["session_id"]

    @staticmethod
    def message(session, topic="test", data=None):
        return Message(topic, data or {}, {"session": Session(session).serialize()})

    def ocp(self, session, verb):
        self.bus.emit(self.message(session, f"ovos.common_play.{SKILL}.{verb}"))

    def play(self, *sessions):
        for session in sessions:
            self.ocp(session, "play")
        self.states.clear()

    def state(self, session):
        def handler(message):
            return self.skill.is_playing, self.skill.is_paused
        return handler(self.message(session))


@pytest.fixture
def rig():
    made = Rig()
    yield made
    made.skill.default_shutdown()


@pytest.mark.parametrize("ended,other", ORDERS)
@pytest.mark.parametrize("how", ["ocp", "stop", "won"])
def test_the_end_of_one_game_leaves_the_other_running(rig, how, ended, other):
    rig.play(ended, other)
    if how == "ocp":
        rig.ocp(ended, "stop")
    elif how == "stop":
        rig.bus.emit(rig.message(ended, f"{SKILL}.stop"))
    else:  # the last command wins the game, and the skill calls stop_game()
        rig.skill._async_cmd(rig.message(ended, data={"utterances": ["win"]}))

    assert rig.state(ended) == (False, False)
    assert rig.state(other) == (True, False)
    assert rig.skill.stopped == [ended]
    assert set(rig.states) == {(ended, PlayerState.STOPPED)}
    assert set(rig.closed) == {ended}


@pytest.mark.parametrize("paused,other", ORDERS)
def test_pause_and_resume_act_on_one_session(rig, paused, other):
    rig.play(paused, other)
    rig.ocp(paused, "pause")
    assert rig.state(paused) == (True, True)
    assert rig.state(other) == (True, False)
    rig.ocp(other, "resume")
    assert rig.state(paused) == (True, True)
    rig.ocp(paused, "resume")
    assert rig.state(paused) == (True, False)


def test_only_a_session_that_plays_is_asked_to_converse(rig, monkeypatch):
    monkeypatch.setattr("ovos_workshop.skills.ovos.OVOSSkill.skill_will_match",
                        lambda *args, **kwargs: False)
    rig.play("kitchen")
    data = {"utterances": ["go north"], "lang": "en-US"}
    assert rig.skill.can_converse(rig.message("kitchen", data=data))
    assert not rig.skill.can_converse(rig.message("office", data=data))


@pytest.mark.parametrize("ended,other", ORDERS)
def test_a_skill_that_sets_the_flag_itself(ended, other):
    rig = Rig(SelfStartingGame)
    rig.play(ended, other)
    assert rig.state(ended) == rig.state(other) == (True, False)
    rig.ocp(ended, "stop")
    assert rig.state(ended) == (False, False)
    assert rig.state(other) == (True, False)
    rig.skill.default_shutdown()


def in_thread(function, *args):
    """Call it with no message in the call stack."""
    result = []
    thread = threading.Thread(target=lambda: result.append(function(*args)))
    thread.start()
    thread.join(10)
    return result[0]


@pytest.mark.parametrize("session", ["kitchen", "default"])
def test_a_thread_ends_the_only_game(rig, session):
    rig.play(session)
    assert in_thread(lambda: rig.skill.is_playing)
    assert in_thread(rig.skill.stop_game)
    assert rig.state(session) == (False, False)
    assert rig.skill.stopped == [session]
    assert rig.states == [(session, PlayerState.STOPPED)]
    assert rig.closed == [session]
    assert not in_thread(rig.skill.stop_game)


def test_a_thread_never_guesses_between_two_games(rig):
    rig.play("kitchen", "office")
    assert in_thread(lambda: rig.skill.is_playing)
    assert not in_thread(rig.skill.stop_game)
    assert rig.skill.stopped == []
    assert in_thread(rig.skill.stop_game, rig.message("office"))
    assert rig.skill.stopped == ["office"]
    assert rig.state("kitchen") == (True, False)


@pytest.mark.parametrize("handled", [None, "kitchen"])
def test_shutdown_ends_every_game(rig, handled):
    rig.play("kitchen", "office")

    def unload(message):
        rig.skill.default_shutdown()

    unload(handled and rig.message(handled))
    assert sorted(rig.skill.stopped) == ["kitchen", "office"]


class TalkingGame(Game):
    """Speaks at the start, on save and at the end."""

    def on_play_game(self):
        self.speak("start")

    def on_save_game(self):
        self.speak("save")

    def on_stop_game(self):
        self.speak("end")


@pytest.fixture
def talking():
    """Two satellites play, each in its own language."""
    rig = Rig(TalkingGame)
    rig.spoken = {}
    rig.bus.on("speak", lambda m: rig.spoken.setdefault(m.data["utterance"], []).append(
        (rig.session(m), m.data["lang"], m.context.get("source"), m.context.get("destination"))))
    yield rig
    rig.skill.default_shutdown()


KITCHEN = ("kitchen", "pt-PT", "audio", "satellite-kitchen")
OFFICE = ("office", "da-DK", "audio", "satellite-office")


def start(rig, player):
    session, lang, source, destination = player
    rig.bus.emit(Message(f"ovos.common_play.{SKILL}.play", {}, {
        "session": Session(session, lang=lang).serialize(),
        "source": source, "destination": destination}))


def test_a_thread_speaks_to_the_player_at_the_end(talking):
    start(talking, KITCHEN)
    assert in_thread(talking.skill.stop_game)
    assert talking.spoken == {"start": [KITCHEN], "end": [KITCHEN]}


@pytest.mark.parametrize("handled", [None, "default"])
def test_shutdown_saves_each_game_and_speaks_to_each_player(talking, handled):
    talking.skill.settings["auto_save"] = True
    start(talking, KITCHEN)
    start(talking, OFFICE)

    def unload(message):
        talking.skill.default_shutdown()

    unload(handled and talking.message(handled))
    assert talking.spoken == {verb: [KITCHEN, OFFICE] for verb in ("start", "save", "end")}


def test_stop_saves_and_ends_only_the_game_that_is_stopped(talking):
    talking.skill.settings["auto_save"] = True
    start(talking, KITCHEN)
    start(talking, OFFICE)
    talking.bus.emit(Message(f"{SKILL}.stop", {}, {
        "session": Session("office", lang="da-DK").serialize(),
        "source": "audio", "destination": "satellite-office"}))
    assert talking.spoken["save"] == talking.spoken["end"] == [OFFICE]
