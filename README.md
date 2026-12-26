# ovos-workshop

<!-- agent-hint
covers: purpose, install, quickstart, configuration keys, links into docs/
source: pyproject.toml, ovos_workshop/skills/ovos.py, ovos_workshop/decorators/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

ovos-workshop is the Python library with the base classes and decorators for
OpenVoiceOS skills. A skill is a subclass of `OVOSSkill`. `ovos-core` loads a
skill from an installed package. `ovos-skill-launcher` can also load a skill
folder.

## Install

```bash
uv pip install --prerelease=allow ovos-workshop
```

The `--prerelease=allow` flag is necessary. These pages describe features that
the prereleases have and the stable release does not have.

## Quickstart

Make a folder with this layout:

```text
my_skill/
  __init__.py
  locale/en-US/hello.intent
  locale/en-US/hello_response.dialog
```

`__init__.py`:

```python
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills.ovos import OVOSSkill


class HelloWorldSkill(OVOSSkill):
    @intent_handler("hello.intent")
    def handle_hello(self, message):
        self.speak_dialog("hello_response")
```

`locale/en-US/hello.intent` holds one sample sentence on each line:

```text
hello world
say hello
```

`locale/en-US/hello_response.dialog` holds the answers. The skill picks one:

```text
Hello from my skill.
```

Start the skill against a running OpenVoiceOS message bus. The launcher waits
until `ovos-core` is ready, then it loads the folder:

```bash
ovos-skill-launcher my-skill.author ./my_skill
```

To publish the skill as a package, declare the class in the `opm.skill` entry
point group. The entry point name is the skill id. The package must include the
`locale` folder.

```toml
[project.entry-points."opm.skill"]
"my-skill.author" = "my_skill:HelloWorldSkill"
```

## Configuration

These keys select the plugins that read an answer of the user. Set a key in the
skill `settings.json`, or under `skills` in `mycroft.conf`. The skill setting
has priority.

<!-- check: defaults ovos_workshop/skills/ovos.py -->
| Key | Default | Used by |
|---|---|---|
| `ask_yesno_plugin` | `'ovos-yes-no-plugin'` | `ask_yesno` |
| `ask_selection_plugin` | `'ovos-option-matcher-fuzzy-plugin'` | `ask_selection` |

## Documentation

| Page | Contents |
|---|---|
| [OVOS technical manual: workshop overview](https://openvoiceos.github.io/beta-technical-manual/workshop-overview/) | How the library fits into OpenVoiceOS |
| [Documentation index](docs/index.md) | All pages in reading order |
| [Skill classes](docs/skill-classes.md) | The base class to choose |
| [OVOSSkill](docs/ovos-skill.md) | Lifecycle, hooks, intents and context |
| [Speak and ask](docs/skill-interaction.md) | Speech, questions and vocabulary matches |
| [Resource files](docs/resource-files.md) | Locale files and supported languages |

## License

Apache 2.0. See [LICENSE](LICENSE).
