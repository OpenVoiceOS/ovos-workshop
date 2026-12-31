# OVOSSkill

<!-- agent-hint
covers: constructor, startup, hooks, properties, events, intents, context, stop, shutdown
source: ovos_workshop/skills/ovos.py
generated: no
verify: python3 docs/check_examples.py
see: skill-interaction.md, decorators.md
-->

This page describes what every skill inherits from `OVOSSkill`.

## Constructor and startup

`ovos-core` and the skill launcher make a skill with `bus` and `skill_id`. A
skill that defines `__init__` must pass `*args` and `**kwargs` to the base
class. The skill starts only when it has both `bus` and `skill_id`.

```python
from ovos_workshop.skills.ovos import OVOSSkill


class MySkill(OVOSSkill):
    def __init__(self, *args, **kwargs):
        self.count = 0
        super().__init__(*args, **kwargs)
```

Startup does these steps in order:

1. It loads the settings and connects to the bus.
2. It loads the dialog, vocabulary and regex files.
3. It registers the decorated handlers.
4. It calls `initialize()`.
5. On the first run, it speaks the text of `get_intro_message()`.
6. It reports the skill as ready with `ovos.skill.loaded`.

If a step raises an error, the skill shuts down and the error continues to the
caller.

## Hooks

<!-- check: signatures ovos_workshop/skills/ovos.py OVOSSkill -->
| Method | Purpose |
|---|---|
| `initialize()` | Set up after the handlers are registered |
| `get_intro_message()` | Return a dialog name or text for the first run |
| `stop()` | Stop the activity of the skill |
| `stop_session(session)` | Stop the activity of one session |
| `can_stop(message)` | Say if the skill has something to stop |
| `shutdown()` | Release resources before unload |

The `runtime_requirements` class property returns a `RuntimeRequirements`
object. Override it to declare the network or GUI needs of the skill.

## Stop

If you override `stop` or `stop_session`, you must also override `can_stop`.
The base `can_stop` raises an error in that case, and the skill then does not
answer the stop question of the pipeline.

`stop_session` runs first. When it returns `True`, `stop` does not run. A stop
message to the skill also ends a `get_response` wait in that session, whatever
the two methods return.

```python
from ovos_workshop.skills.ovos import OVOSSkill


class TimerSkill(OVOSSkill):
    running = False

    def can_stop(self, message):
        return self.running

    def stop(self):
        self.running = False
        return True
```

## Properties

| Property | Value |
|---|---|
| `lang` | Language of the message in progress, else `core_lang` |
| `core_lang` | The `lang` value of the configuration |
| `secondary_langs` | The `secondary_langs` of the configuration, without `core_lang` |
| `native_langs` | The set of `core_lang` and the secondary languages |
| `location`, `location_pretty`, `location_timezone` | Location preferences of the session |
| `system_unit`, `date_format`, `time_format` | Unit and format preferences |
| `settings` | See [Settings](settings.md) |
| `file_system` | See [Files](filesystem.md) |
| `resources` | Resource files for `lang` |
| `bus`, `gui`, `enclosure`, `log` | Bus client, GUI interface, enclosure interface, logger |
| `translator`, `lang_detector` | Language plugins from the configuration |

## Bus events

`add_event` connects a handler to a bus message type. `remove_event(name)`
removes it. When a handler raises an error, the skill speaks the `skill_error`
dialog. Set `speak_errors=False` to prevent that. The message carries the name
in `meta.dialog`, so a client can tell the failure from an answer in any
language.

<!-- check: signatures ovos_workshop/skills/ovos.py OVOSSkill -->
| Method |
|---|
| `add_event(name, handler, handler_info=None, once=False, speak_errors=True, activation=None, is_intent=False, intent_name=None)` |
| `remove_event(name)` |

## Intents

The `intent_handler` decorator is the usual way to register an intent.
`register_intent` and `register_intent_file` do the same work at run time. The
other `register_` methods add words, slot values and regular expressions.
`disable_intent` turns an intent off and `enable_intent` registers it again.
`enable_intent` keeps `required_slots`, but it drops the `voc_blacklist`,
`requires_context` and `excludes_context` of the intent.
`skill_will_match` says if an intent of this skill matches a sentence.

<!-- check: signatures ovos_workshop/skills/ovos.py OVOSSkill -->
| Method |
|---|
| `register_intent(intent_parser, handler, voc_blacklist=None, requires_context=None, excludes_context=None, required_slots=None)` |
| `register_intent_file(intent_file, handler, voc_blacklist=None, requires_context=None, excludes_context=None, required_slots=None)` |
| `register_entity_file(entity_file)` |
| `register_vocabulary(entity, entity_type, lang=None)` |
| `register_regex(regex_str, lang=None)` |
| `disable_intent(intent_name)` |
| `enable_intent(intent_name)` |
| `skill_will_match(utterance, lang=None, timeout=0.8, exclude_pipeline=None, session=None)` |

A string `intent_parser` must end in `.intent`. An `IntentBuilder` object makes
a keyword intent. Import it with
`from ovos_workshop.intents import IntentBuilder`.

A skill registers each `.entity` file of a language when it loads that
language. To turn this off, set `skills.auto_register_entity_files` to `false`
in `mycroft.conf`.

## Intent context

<!-- check: signatures ovos_workshop/skills/ovos.py OVOSSkill -->
| Method |
|---|
| `set_context(context, word='', origin='', turns_remaining=None, expires_at=None)` |
| `remove_context(context)` |
| `set_cross_skill_context(context, word='', turns_remaining=None, expires_at=None)` |
| `remove_cross_skill_context(context)` |

`set_context` writes a context that only the intents of this skill use.
`set_cross_skill_context` writes a context that all skills see. Without
`expires_at`, a context expires after `context.timeout` minutes.

In a session other than `default`, `remove_context` outside an utterance can
leave the context on
([issue 847](https://github.com/OpenVoiceOS/ovos-workshop/issues/847)).

## Shutdown

The loader calls `shutdown()` and then `default_shutdown()`. `default_shutdown`
does these steps:

1. It calls `stop()`.
2. It stores changed settings and stops the settings watcher.
3. It closes the GUI of the skill.
4. It stops the event scheduler and removes the bus handlers.
5. It emits `detach_skill`.

---
[← Prev](skill-classes.md) · [Home](index.md) · [Next →](decorators.md)
