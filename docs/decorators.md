# Decorators

<!-- agent-hint
covers: every decorator, its signature and its import path
source: ovos_workshop/decorators
generated: no
verify: python3 docs/check_examples.py
see: ovos-skill.md, intent-layers.md
-->

Decorators mark the methods that the skill registers at startup. Unless a
section says other, import them from `ovos_workshop.decorators`.

## Intents and context

<!-- check: signatures ovos_workshop/decorators/__init__.py - -->
| Decorator | Effect |
|---|---|
| `intent_handler(intent_parser, voc_blacklist=None, requires_context=None, excludes_context=None, required_slots=None)` | Register the method for an intent |
| `adds_context(context, words='')` | Set a context after the method runs |
| `removes_context(context)` | Remove a context after the method runs |

`intent_parser` is the name of an `.intent` file or an `IntentBuilder` object.
You can stack `intent_handler` decorators on one method.

- `voc_blacklist` lists `.voc` names whose words block the match. It applies
  only to `.intent` files.
- `requires_context` and `excludes_context` list context keys that the intent
  service checks. An entry is a key, or a mapping with `key` and `scope`.
- `required_slots` lists slots that a match must fill. It applies only to
  `.intent` files.

```python
from ovos_workshop.decorators import intent_handler
from ovos_workshop.intents import IntentBuilder
from ovos_workshop.skills.ovos import OVOSSkill


class LightSkill(OVOSSkill):
    @intent_handler("turn_on.intent", required_slots=["room"])
    def handle_turn_on(self, message):
        self.speak_dialog("turning_on", {"room": message.data["room"]})

    @intent_handler(IntentBuilder("StatusIntent").require("light_status"))
    def handle_status(self, message):
        self.speak_dialog("status")
```

## Converse, fallback and common query

<!-- check: signatures ovos_workshop/decorators/__init__.py - -->
| Decorator | Effect |
|---|---|
| `converse_handler(func)` | Make the method the `converse` of the skill |
| `conversational_intent(intent_file)` | Match an `.intent` file during converse |
| `fallback_handler(priority=50)` | Make the method the fallback handler |
| `common_query(callback=None)` | Answer a general question |

Write `converse_handler` without parentheses. A skill has one converse handler,
one fallback handler and one common query handler.

`converse_handler` and `conversational_intent` work only in a
`ConversationalSkill`. `fallback_handler` works only in a `FallbackSkill`. In
another class they have no effect.

A `common_query` method takes `(phrase, lang)` and returns `(answer, confidence)`.
The skill gives the answer only when the confidence is 0.5 or more.

## Screen, application and API

<!-- check: signatures ovos_workshop/decorators/__init__.py - -->
| Decorator | Effect |
|---|---|
| `resting_screen_handler(name)` | Show this screen when the device is idle |
| `homescreen_app(icon, name=None)` | Add an application icon to the home screen |
| `skill_api_method(func)` | Offer the method to other skills |

The `homescreen_app` icon is a file in the `gui` folder of the skill. Write
`skill_api_method` without parentheses.

## Stoppable handlers

A killable method runs in its own thread, and a bus message stops it.

<!-- check: signatures ovos_workshop/decorators/killable.py - -->
| Decorator |
|---|
| `killable_intent(msg='mycroft.skills.abort_execution', callback=None, react_to_stop=True, call_stop=True, stop_tts=True)` |
| `killable_event(msg='mycroft.skills.abort_execution', exc=AbortEvent, callback=None, react_to_stop=False, call_stop=False, stop_tts=False, check_skill_id=False)` |

Only a message of the same session stops the method. With `react_to_stop`, a
stop command for the skill also stops it. The wrapper returns the thread, not
the return value of the method.

```python
from ovos_workshop.decorators import intent_handler, killable_intent
from ovos_workshop.skills.ovos import OVOSSkill


class CountSkill(OVOSSkill):
    @intent_handler("count.intent")
    @killable_intent()
    def handle_count(self, message):
        for number in range(1, 100):
            self.speak(str(number), wait=True)

    def can_stop(self, message):
        return True

    def stop(self):
        return True
```

## Intent layers

Import these from `ovos_workshop.decorators`. See
[Intent layers](intent-layers.md).

<!-- check: signatures ovos_workshop/decorators/layers.py - -->
| Decorator |
|---|
| `layer_intent(intent_parser, layer_name)` |
| `enables_layer(layer_name)` |
| `disables_layer(layer_name)` |
| `replaces_layer(layer_name, intent_list)` |
| `removes_layer(layer_name)` |
| `resets_layers()` |

## Common Playback

Import these from `ovos_workshop.decorators.ocp`. Write them with parentheses.
They work only in an `OVOSCommonPlaybackSkill`.

<!-- check: signatures ovos_workshop/decorators/ocp.py - -->
| Decorator |
|---|
| `ocp_search()` |
| `ocp_play()` |
| `ocp_pause()` |
| `ocp_resume()` |
| `ocp_next()` |
| `ocp_previous()` |
| `ocp_featured_media()` |

---
[← Prev](ovos-skill.md) · [Home](index.md) · [Next →](skill-interaction.md)
