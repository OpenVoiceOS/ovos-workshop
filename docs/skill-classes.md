# Skill classes

<!-- agent-hint
covers: each base class, when to use it, its limits
source: ovos_workshop/skills, ovos_workshop/app.py
generated: no
verify: python3 docs/check_examples.py
see: ovos-skill.md, game-skill.md
-->

This page helps you to choose the base class of a skill. `OVOSSkill` is the
parent of every other class on this page.

<!-- check: classes -->
| Class | Module | Bases |
|---|---|---|
| `OVOSSkill` | `ovos_workshop.skills.ovos` | none |
| `ConversationalSkill` | `ovos_workshop.skills.converse` | `OVOSSkill` |
| `ActiveSkill` | `ovos_workshop.skills.active` | `ConversationalSkill` |
| `PassiveSkill` | `ovos_workshop.skills.passive` | `ActiveSkill` |
| `FallbackSkill` | `ovos_workshop.skills.fallback` | `OVOSSkill` |
| `OVOSCommonPlaybackSkill` | `ovos_workshop.skills.common_play` | `OVOSSkill` |
| `OVOSGameSkill` | `ovos_workshop.skills.game_skill` | `OVOSCommonPlaybackSkill` |
| `ConversationalGameSkill` | `ovos_workshop.skills.game_skill` | `OVOSGameSkill`, `ConversationalSkill` |
| `UniversalSkill` | `ovos_workshop.skills.auto_translatable` | `OVOSSkill` |
| `UniversalFallback` | `ovos_workshop.skills.auto_translatable` | `UniversalSkill`, `FallbackSkill` |
| `IdleDisplaySkill` | `ovos_workshop.skills.idle_display_skill` | `OVOSSkill` |
| `OVOSAbstractApplication` | `ovos_workshop.app` | `OVOSSkill` |

## OVOSSkill

Use `OVOSSkill` for a skill that answers intents. See [OVOSSkill](ovos-skill.md).

## ConversationalSkill

Use `ConversationalSkill` when the skill must read the next utterances before
the intent engines read them. Implement two methods:

- `can_converse(message)` returns `True` when the skill takes the utterance.
  The utterances are in `message.data["utterances"]`.
- `converse(message)` handles the utterance. It can also take `utterances` and
  `lang` as parameters.

The converse pipeline of `ovos-core` asks only the skills that are in the
converse list of the session. It asks `can_converse` first. It calls `converse`
on one skill that answered `True`.

`activate(duration_minutes=None)` asks the intent service to add the skill to
that list. `deactivate()` asks it to remove the skill. `ovos-core` removes a
skill after `skills.converse.timeout` seconds without a new activation. The
default is 300 seconds. `ovos-core` does not read `duration_minutes`.

`handle_activate(message)` and `handle_deactivate(message)` are empty hooks.
`handle_deactivate` runs after a successful deactivate request. A converse
timeout does not call it.

`register_converse_intent(intent_file, handler)` and the
`conversational_intent` decorator add `.intent` files. The skill matches them
in a converse request, before it calls `converse`. Thus `can_converse` must
return `True` for them to match. The skill settings `strict_intents` and
`min_intent_conf` control that match:

<!-- check: defaults ovos_workshop/skills/converse.py -->
| Setting | Default |
|---|---|
| `strict_intents` | `False` |
| `min_intent_conf` | `0.5` |

```python
from ovos_workshop.skills.converse import ConversationalSkill


class EchoSkill(ConversationalSkill):
    def can_converse(self, message):
        return any(u.startswith("echo") for u in message.data["utterances"])

    def converse(self, message):
        self.speak(message.data["utterances"][0])
        return True
```

## ActiveSkill and PassiveSkill

`ActiveSkill` calls `activate()` one time, when the skill connects to the bus.
It does not activate itself again. `ovos-core` removes it from the converse
list after the converse timeout, as it removes any other skill. Its
`handle_skill_deactivated` method has no bus subscription. To stay in the list,
the skill must call `activate()` again before the timeout.

`PassiveSkill` is deprecated and a later major release removes it. It has no
`can_converse`, so the converse pipeline does not call its `converse`.

## FallbackSkill

A fallback skill gets an utterance that no earlier pipeline stage matched. You
must implement `can_answer(message)`. The class does not construct without it.
Register one handler with the `fallback_handler` decorator or with
`register_fallback(handler, priority)`. The handler takes the message and
returns `True` when it answered.

A lower number runs first. `ovos-core` puts the priorities in three stages:

| Priority | Stage |
|---|---|
| 1 to 5 | high |
| 6 to 90 | medium |
| 91 to 101 | low |

The pipeline does not select a skill with priority 0. To override a priority,
set `skills.fallbacks.fallback_priorities.<skill_id>` in `mycroft.conf`.

```python
from ovos_workshop.decorators import fallback_handler
from ovos_workshop.skills.fallback import FallbackSkill


class LastResortSkill(FallbackSkill):
    def can_answer(self, message):
        return True

    @fallback_handler(priority=95)
    def handle_fallback(self, message):
        self.speak("I cannot help with that.")
        return True
```

## OVOSCommonPlaybackSkill

This class connects a skill to OVOS Common Playback (OCP). It is the base of
the game classes. A search handler has the `ocp_search` decorator and returns
media results. The `ocp_play`, `ocp_pause` and `ocp_resume` decorators mark the
player controls. For a new media catalog, write a media provider plugin in the
`opm.media.provider` group of `ovos-plugin-manager`.

The class takes `supported_media`, `skill_icon` and `skill_voc_filename` in its
constructor. `register_ocp_keyword(media_type, label, samples, langs=None)`
adds keywords that the OCP pipeline reads.

## IdleDisplaySkill

This class is for a home screen. Implement `handle_idle()`. The skill
registers itself with the home screen manager and calls `handle_idle()` when
the manager selects it.

## OVOSAbstractApplication

Use it for a program that needs the skill methods and that you start yourself.
See [Applications](app.md).

---
[← Prev](index.md) · [Home](index.md) · [Next →](ovos-skill.md)
