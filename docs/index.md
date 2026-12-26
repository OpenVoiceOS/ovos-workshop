# ovos-workshop documentation

<!-- agent-hint
covers: entry page, quickstart pointer, table of pages
source: ovos_workshop/locale, ovos_workshop/skills/ovos.py
generated: no
verify: python3 docs/check_examples.py
see: skill-classes.md
-->

Base classes and decorators for OpenVoiceOS skills. The package ships locale
files in <!-- check: localecount -->47 language folders.

## Quickstart

```bash
uv pip install --prerelease=allow ovos-workshop
```

```python
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills.ovos import OVOSSkill


class HelloWorldSkill(OVOSSkill):
    @intent_handler("hello.intent")
    def handle_hello(self, message):
        self.speak_dialog("hello_response")
```

The [README](../README.md) shows the locale files and the launch command.

## Pages

<!-- check: pages -->
| Page | What you get |
|---|---|
| [Skill classes](skill-classes.md) | The base class to choose |
| [OVOSSkill](ovos-skill.md) | Lifecycle, hooks, intents, context and stop |
| [Decorators](decorators.md) | Every decorator with its signature |
| [Speak and ask](skill-interaction.md) | Speech, questions and vocabulary matches |
| [Resource files](resource-files.md) | Locale files, lookup order and languages |
| [Settings](settings.md) | `settings.json`, defaults and change callbacks |
| [Files](filesystem.md) | The data folder of a skill |
| [Scheduled events](scheduled-events.md) | Run a handler later or on a period |
| [Intent layers](intent-layers.md) | Turn groups of intents on and off |
| [Game skills](game-skill.md) | Base classes for voice games |
| [Translated skills](auto-translatable.md) | Skills that use a translation plugin |
| [Skill API](skill-api.md) | Call the methods of another skill |
| [Applications](app.md) | A skill object that your own program starts |
| [Skill launcher](skill-launcher.md) | Run one skill in its own process |
| [Permissions](permissions.md) | Block skills and limit converse and fallback |
