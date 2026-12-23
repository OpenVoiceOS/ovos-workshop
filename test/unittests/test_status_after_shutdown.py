import pytest

from ovos_utils.fakebus import FakeBus, Message
from ovos_workshop.skills.ovos import OVOSSkill


@pytest.mark.parametrize("query", ["is_alive", "is_ready", "all_loaded"])
def test_a_shut_down_skill_answers_no_status_query(query):
    bus = FakeBus()
    skill = OVOSSkill(bus=bus, skill_id="status.test")
    answers = []
    bus.on(f"mycroft.status.test.{query}.response", answers.append)

    skill.default_shutdown()
    bus.emit(Message(f"mycroft.status.test.{query}"))

    assert answers == []
