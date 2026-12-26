# Intent layers

<!-- agent-hint
covers: layer decorators, the IntentLayers object, limits
source: ovos_workshop/decorators/layers.py
generated: no
verify: python3 docs/check_examples.py
see: game-skill.md, decorators.md
-->

An intent layer is a named group of keyword intents that match only while the
layer is active. Each layer is an intent context, so it applies to one session.

## Decorators

<!-- check: signatures ovos_workshop/decorators/layers.py - -->
| Decorator | Effect |
|---|---|
| `layer_intent(intent_parser, layer_name)` | Put an intent in a layer |
| `enables_layer(layer_name)` | Activate the layer after the method runs |
| `disables_layer(layer_name)` | Deactivate the layer after the method runs |
| `replaces_layer(layer_name, intent_list)` | Change the list of intent names of the layer |
| `removes_layer(layer_name)` | Deactivate and forget the layer |
| `resets_layers()` | Deactivate all layers |

The last five decorators discard the return value of the method.

`layer_intent` limits an `IntentBuilder` intent only. It adds the layer context
as a required keyword. It does not limit an `.intent` file: that intent matches
when the layer is off too.

## Example

```python
from ovos_workshop.decorators import enables_layer, intent_handler
from ovos_workshop.decorators import layer_intent, resets_layers
from ovos_workshop.intents import IntentBuilder
from ovos_workshop.skills.ovos import OVOSSkill


class DoorSkill(OVOSSkill):
    @intent_handler("enter.intent")
    @enables_layer("room")
    def handle_enter(self, message):
        self.speak_dialog("in_the_room")

    @layer_intent(IntentBuilder("LeaveIntent").require("leave"), "room")
    @resets_layers()
    def handle_leave(self, message):
        self.speak_dialog("goodbye")
```

The skill needs `enter.intent` and `leave.voc` in its locale folder.

## The IntentLayers object

`self.intent_layers` holds the layers of the skill.

<!-- check: signatures ovos_workshop/decorators/layers.py IntentLayers -->
| Method | Effect |
|---|---|
| `update_layer(layer_name, intent_list=None)` | Make a layer, or add intent names to it |
| `activate_layer(layer_name)` | Set the context of the layer |
| `deactivate_layer(layer_name)` | Remove the context of the layer |
| `remove_layer(layer_name)` | Deactivate and forget the layer |
| `replace_layer(layer_name, intent_list=None)` | Change the list of intent names |
| `reset()` | Deactivate the active layers |
| `is_active(layer_name, session=None)` | Say if the layer is on in the session |

`activate_layer` and `deactivate_layer` do nothing for a layer that does not
exist.

The list of intent names is a record only. `update_layer`, `replace_layer` and
the `replaces_layer` decorator do not change which intents match. Only
`layer_intent` limits an intent to a layer.

## Limits

- A layer expires after `context.timeout` minutes, also when the skill still
  needs it
  ([issue 835](https://github.com/OpenVoiceOS/ovos-workshop/issues/835)).
- All sessions share one list of active layers. After `reset()` in one session,
  `reset()` in another session can do nothing, and its layers stay active
  ([issue 836](https://github.com/OpenVoiceOS/ovos-workshop/issues/836)).
- In a session other than `default`, a layer that you turn off outside an
  utterance can stay on
  ([issue 847](https://github.com/OpenVoiceOS/ovos-workshop/issues/847)).

---
[← Prev](scheduled-events.md) · [Home](index.md) · [Next →](game-skill.md)
