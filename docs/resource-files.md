# Resource files

<!-- agent-hint
covers: resource file types, lookup order, user overrides, package locale files, languages
source: ovos_workshop/resource_files.py, ovos_workshop/locale
generated: no
verify: python3 docs/check_examples.py
see: skill-interaction.md
-->

This page describes the locale files of a skill and the files that the package
ships.

## Layout

Put the files of one language in `locale/<lang>/` in the skill folder. You can
use subfolders. The library also reads the older layout with `dialog`, `vocab`,
`regex` and `gui` folders.

<!-- check: restypes -->
| Extension | Contents |
|---|---|
| `.dialog` | Sentences that the skill speaks |
| `.intent` | Sample sentences of an intent |
| `.entity` | Values of a slot |
| `.voc` | Vocabulary words |
| `.rx` | Regular expressions |
| `.list` | A list of items |
| `.value` | Name and value pairs, separated by a comma |
| `.template` | Text template lines |
| `.word` | A single word |
| `.blacklist` | Phrases that block the intent or slot of the same name |
| `.required` | Words of which the intent of the same name needs one |
| `.json` | JSON data, such as `skill.json` |
| `.qml` | GUI page |

The loaders skip empty lines and lines that start with `#`. In a dialog,
`{{name}}` and `{name}` are slots that `data` fills. A `.voc` line can hold
alternatives such as `(a|b)` and optional words such as `[x]`.

## Lookup order

The language folder is the nearest match for the session language. An exact
folder name wins. Without one, a folder of a close variant of the language is
used.

The library searches a file in this order:

1. The user folder `~/.local/share/mycroft/resources/<skill_id>/`, in
   `locale/<lang>/`, in the resource subfolder, or in `<lang>/`.
2. The skill folder.
3. The `locale` folder of the package.

A user `.dialog` file replaces the skill file of the same name.

## Package files

The package ships these files:

- `cancel.voc`, which `get_response` reads.
- `word_connectors.json`, the words for "and" and "or" in spoken lists.
- `euphony.json` for some languages, the sound rules of those words.
- The `skill_error` dialog, which the skill speaks when a handler fails.
- The `cant_save_game`, `cant_load_game`, `game_pause`, `game_unpause` and
  `no_media_available` dialogs.

`speak_dialog` reads dialogs from the skill folder and the user folder only. It
does not read the package dialogs. A game skill or a playback skill must ship
its own copy of the game and media dialogs. Without a copy, it speaks the name
of the dialog.

## Languages

The first rows are the leader languages of OpenVoiceOS. A `.dialog` file in the
package can be a machine translation that no native speaker checked. Such a file
starts with a comment line that says so. The `.json` files cannot hold that
comment, so they do not show if a native speaker checked them.

<!-- check: languages -->
| Language | Package folder | `cancel.voc` |
|---|---|---|
| `pt-PT` | `pt-PT` | no |
| `pt-BR` | `pt-BR` | no |
| `es-CO` | none, the lookup takes `es-ES` | no |
| `fr-FR` | `fr-FR` | yes |
| `it-IT` | `it-IT` | no |
| `de-DE` | `de-DE` | no |
| `nl-NL` | `nl-NL` | yes |
| `da-DK` | `da-DK` | yes |
| `kab` | `kab` | yes |
| `hi-IN` | `hi-IN` | no |
| `bn-IN` | none | no |
| `mwr` | none | no |

The other folders with `cancel.voc` are
<!-- check: othercancel -->`en-US` and `gl-ES`.

The other folders without `cancel.voc` are:

<!-- check: otherlocales -->
`an-ES`, `ar-SA`, `ast-ES`, `az-AZ`, `bg-BG`, `ca-ES`, `cs-CZ`, `el-GR`,
`es-ES`, `et-EE`, `eu-ES`, `fa-IR`, `fi-FI`, `he-IL`, `hr-HR`, `hu-HU`,
`id-ID`, `ja-JP`, `ko-KR`, `lt-LT`, `lv-LV`, `ms-MY`, `nb-NO`, `oc-FR`,
`pl-PL`, `ro-RO`, `ru-RU`, `sk-SK`, `sl-SI`, `sv-SE`, `sw-KE`, `th-TH`,
`tr-TR`, `uk-UA`, `vi-VN`, `zh-CN`

---
[← Prev](skill-interaction.md) · [Home](index.md) · [Next →](settings.md)
