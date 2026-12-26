# Settings

<!-- agent-hint
covers: settings.json, defaults, change callback, private settings, settings keys the library reads
source: ovos_workshop/skills/ovos.py, ovos_workshop/settings.py
generated: no
verify: python3 docs/check_examples.py
see: filesystem.md
-->

This page describes where a skill keeps its settings and how it reacts to a
change.

## The settings file

`self.settings` is a JSON file at
`~/.config/mycroft/skills/<skill_id>/settings.json`. The base folder follows
the XDG variables and the OpenVoiceOS configuration folder name.

Assign keys as in a dictionary. The library stores changed settings after each
handler and at shutdown. `self.settings.store()` stores them at once.

To give default values, pass a dictionary as `settings` to the constructor of
the base class. A key that the file does not have gets the default.

## Changes at run time

`ovos-core` watches the settings files and emits
`ovos.skills.settings_changed`. The skill then reads its file again. A
`mycroft.skills.settings.changed` message can also carry new values.

Set `settings_change_callback` to a function that takes no argument. The skill
calls it after a change.

```python
from ovos_workshop.skills.ovos import OVOSSkill


class UnitSkill(OVOSSkill):
    def initialize(self):
        self.settings_change_callback = self.on_settings_changed
        self.on_settings_changed()

    def on_settings_changed(self):
        self.unit = self.settings.get("unit", "metric")
```

The skill starts its own file watcher when `monitor_own_settings` is `True`,
and after a `mycroft.skills.settings.changed` message. Use it in a process that
has no `ovos-core` to watch the file.

## Keys that the library reads

<!-- check: defaults ovos_workshop/skills/ovos.py ovos_workshop/skills/converse.py ovos_workshop/skills/game_skill.py -->
| Key | Default | Effect |
|---|---|---|
| `ask_yesno_plugin` | `'ovos-yes-no-plugin'` | Plugin of `ask_yesno` |
| `ask_selection_plugin` | `'ovos-option-matcher-fuzzy-plugin'` | Plugin of `ask_selection` |
| `monitor_own_settings` | `False` | Watch the settings file in the skill |
| `strict_intents` | `False` | No fuzzy match of converse intents |
| `min_intent_conf` | `0.5` | Lowest score of a converse intent |
| `auto_save` | `False` | A game saves on each move and on stop |
| `pause_dialog` | `False` | A game speaks on pause and resume |

The library also writes `__mycroft_skill_firstrun`, which marks the first run.

## Private settings

`self.private_settings` is a second JSON store with the skill id as its name.
`settings2meta` in `ovos_workshop.settings` builds a `skillMetadata` structure
from a dictionary. It makes a field for each `bool`, `str` and `int` value
whose key does not start with `_`.

---
[← Prev](resource-files.md) · [Home](index.md) · [Next →](filesystem.md)
