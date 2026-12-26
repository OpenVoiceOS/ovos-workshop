# AGENTS.md

`ovos-workshop` holds the base classes and decorators of OpenVoiceOS skills.
Every skill subclasses them, and `ovos-core` loads and drives the skills. A
change to a public signature or a bus message affects every skill.

## Map

| Path | Contents |
|---|---|
| `ovos_workshop/skills/` | Skill classes |
| `ovos_workshop/decorators/` | Intent, killable, layer and OCP decorators |
| `ovos_workshop/resource_files.py` | Locale file lookup and loading |
| `ovos_workshop/intents.py` | Intent registration on the bus |
| `ovos_workshop/skill_launcher.py` | Skill loaders and `ovos-skill-launcher` |
| `ovos_workshop/app.py` | Standalone applications |
| `ovos_workshop/locale/` | Dialogs, vocabulary and word connectors |
| `test/unittests/`, `test/end2end/` | Tests |
| `docs/` | User documentation |

## Setup and tests

CI installs the `test` extra and runs both test folders
(`.github/workflows/build_tests.yml` and `coverage.yml`):

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
.venv/bin/pytest test/unittests
.venv/bin/pytest test/end2end
```

`lint.yml` runs the shared lint workflow: `ruff check .` and actionlint on the
workflow files. Only an actionlint finding fails that job. `channel_compat.yml`
runs the unit tests against the alpha constraints of OpenVoiceOS.
`license_tests.yml` checks the licenses of the dependencies.

## Rules that tests and workflows enforce

- Each dialog name that the code speaks has a `.dialog` file in every locale
  folder, with a name of lowercase letters, digits and underscores
  (`test/unittests/test_workshop_dialogs.py`).
- The installed package ships every file of `locale/`
  (`test/unittests/test_locale_lookup.py`).
- `ovos_workshop/version.py` belongs to the release workflow
  (`release_workflow.yml`). Never edit it.

## Conventions

- Branch from `dev`. Open a draft pull request against `dev`. Use conventional
  commit prefixes, and `feat:` only for a change that a user can see.
- Use `uv`, not `pip`. Pin version floors in `pyproject.toml`. Never depend on
  a git URL.
- A regression test fails before the fix and passes after it.
- `killable_intent` reacts to a stop command by default. `killable_event` does
  not.

## Documentation

A change of behaviour updates the matching page in `docs/`. The tables of the
pages mirror the code. Check them with:

```bash
python3 docs/check_examples.py
```
