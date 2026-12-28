# Skill API

<!-- agent-hint
covers: skill_api_method, SkillApi
source: ovos_workshop/skills/api.py, ovos_workshop/decorators/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: decorators.md
-->

This page describes how one skill calls a method of another skill over the
message bus.

## Offer a method

```python
from ovos_workshop.decorators import skill_api_method
from ovos_workshop.skills.ovos import OVOSSkill


class CounterSkill(OVOSSkill):
    @skill_api_method
    def add(self, a, b):
        """Add two numbers."""
        return a + b
```

The skill offers its API methods on the bus. It answers `<skill_id>.public_api`
with the list of methods and their docstrings.

## Call a method

```python
from ovos_workshop.skills.api import SkillApi

counter = SkillApi.get("counter.author")
if counter:
    total = counter.add(2, 3)
```

<!-- check: signatures ovos_workshop/skills/api.py SkillApi -->
| Method | Effect |
|---|---|
| `connect_bus(mycroft_bus)` | Set the bus client of the class |
| `get(skill, api_timeout=3)` | Return an object with the methods, or `None` |

`ovos-core` connects the bus for the skills that it loads. In another process,
call `SkillApi.connect_bus(bus)` first. `get` raises an error without a bus.

`get` returns `None` when the skill does not answer. A skill without API
methods does not answer. A method call waits `api_timeout` seconds and returns
`None` without an answer. Arguments and results travel as message data, so use
values that JSON can hold.

---
[← Prev](auto-translatable.md) · [Home](index.md) · [Next →](app.md)
