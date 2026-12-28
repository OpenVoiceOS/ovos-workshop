# Applications

<!-- agent-hint
covers: OVOSAbstractApplication
source: ovos_workshop/app.py
generated: no
verify: python3 docs/check_examples.py
see: skill-classes.md
-->

This page describes `OVOSAbstractApplication`, a skill object that your own
program makes and runs. No skill loader is necessary.

<!-- check: signatures ovos_workshop/app.py OVOSAbstractApplication -->
| Method | Effect |
|---|---|
| `__init__(skill_id, bus=None, resources_dir=None, gui=None, **kwargs)` | Make and start the application |
| `get_language_dir(base_path=None, lang=None)` | The resource folder for a language, or `None` |
| `clear_intents()` | Remove the intents and their handlers |

Without `bus`, the application connects its own bus client and closes it at
shutdown. Its settings file is
`~/.config/mycroft/apps/<skill_id>/settings.json`. `default_shutdown()` removes
the intents and stops the application.

Intents work only when an intent service runs on the same bus.

```python
from ovos_workshop.app import OVOSAbstractApplication


class Announcer(OVOSAbstractApplication):
    def announce(self):
        self.speak("The program started.")


app = Announcer(skill_id="announcer.author")
app.announce()
app.default_shutdown()
```

---
[← Prev](skill-api.md) · [Home](index.md) · [Next →](skill-launcher.md)
