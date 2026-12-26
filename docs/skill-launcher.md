# Skill launcher

<!-- agent-hint
covers: ovos-skill-launcher, SkillContainer, SkillLoader, PluginSkillLoader
source: ovos_workshop/skill_launcher.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: ovos-skill.md
-->

This page describes how to run one skill in its own process.

## The command

<!-- check: scripts -->
| Command | Effect |
|---|---|
| `ovos-skill-launcher` | Run one skill against a message bus |

```bash
ovos-skill-launcher my-skill.author
ovos-skill-launcher my-skill.author /path/to/my_skill
```

The first argument is the skill id. The second is a skill folder with an
`__init__.py` file. Without the second argument, the launcher looks for a
folder with the name of the skill id in the skill directories. Then it looks
for an installed skill plugin with that id. You can give the id in the
`SKILL_ID` environment variable.

The launcher connects to the message bus and waits until `ovos-core` is ready.
It reloads the skill when `ovos-core` reports ready again. It runs until you
stop it. It sets the log level to `DEBUG`.

Run a skill in one place only. Do not also let `ovos-core` load it.

## Loaders in your code

<!-- check: signatures ovos_workshop/skill_launcher.py SkillContainer -->
| Method of `SkillContainer` | Effect |
|---|---|
| `__init__(skill_id, skill_directory=None, bus=None)` | Choose the skill |
| `run()` | Connect, load and wait for an exit signal |

<!-- check: signatures ovos_workshop/skill_launcher.py SkillLoader -->
| Method of `SkillLoader` | Effect |
|---|---|
| `__init__(bus, skill_directory=None, skill_id=None)` | Load from a folder |
| `load(_=None)` | Load the skill |
| `reload()` | Unload and load again |
| `unload()` | Shut the skill down |
| `activate()` | Allow reloads and load |
| `deactivate()` | Unload and block reloads |

`SkillLoader` watches the skill folder and reloads the skill after a file
changes. `PluginSkillLoader(bus, skill_id).load(skill_class)` loads an installed
skill class and watches no files. Neither loads a skill that is in
`skills.blacklisted_skills`.

---
[← Prev](app.md) · [Home](index.md) · [Next →](permissions.md)
