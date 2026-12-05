# Resource Files

Skills load localized resources from a structured directory layout. Resources are loaded automatically at startup for every language in `native_langs` (`core_lang` + `secondary_langs`).

## Directory Layout

The recommended layout uses a single `locale/` directory:

```
my-skill/
├── locale/
│   ├── en-US/
│   │   ├── my.dialog        # spoken responses
│   │   ├── my.intent        # padatious intent examples
│   │   ├── my.voc           # adapt vocabulary keywords
│   │   ├── my.entity        # adapt entity examples
│   │   ├── my.rx            # regex patterns for adapt
│   │   └── skill.json       # skill metadata (examples for homescreen)
│   └── es-ES/
│       ├── my.dialog
│       └── my.intent
└── gui/
    └── my_page.qml
```

Resources live under `locale/<lang>/` (OVOS-INTENT-2 §2). The legacy `dialog/<lang>/`, `vocab/<lang>/` and `regex/<lang>/` layouts, and flat layouts without a language folder, are not supported.

## Resource Types

| Extension | Type | Description |
|---|---|---|
| `.dialog` | Dialog | Mustache-templated spoken responses (one per line, random selection) |
| `.intent` | Intent | Padatious training examples |
| `.voc` | Vocabulary | Adapt keyword definitions (one keyword per line, first is canonical) |
| `.entity` | Entity | Adapt entity examples |
| `.blacklist` | Blacklist | Phrases that suppress the `.intent` of the same base name |
| `.required` | Required keywords | Keywords of which one must occur for the `.intent` of the same base name to match |
| `.rx` | Regex | Adapt regex patterns |
| `.list` | List | A flat list resource |
| `.word` | Word | A single word |
| `skill.json` | Metadata | `{"examples": ["...", "..."]}` for homescreen example utterances |

## Dialog Files

Each line in a `.dialog` file is a possible response. One line is chosen randomly when `speak_dialog` is called:

```
# my.dialog
Hello there!
Hi! How are you?
Greetings, {name}!
```

Mustache template variables are filled from the `data` dict:

```python
self.speak_dialog("my", data={"name": "Alice"})
```

## Vocab Files (Adapt)

Each line is a keyword variation. The first word on each line is the canonical form:

```
# hello.voc
hello
hi
hey there
good morning
```

Loaded automatically as `HelloKeyword` (file name without extension, CamelCase from `alphanumeric_skill_id`).

A line that does not parse as a template, such as an unbalanced `(a|b` or a
bare `a|b` outside a group (OVOS-INTENT-1 §3.6), is skipped with a warning
that names the file, the skill and the language. The file's other lines still
load. This holds wherever the vocabulary is read: as a keyword list, and when
`.intent` and `.blacklist` files resolve inline `<name>` references from every
`.voc` in the locale (§3.7).

## Intent Files (Padatious)

One example utterance per line. Supports entity slots `{entity}` and alternation `(a | b)`:

```
# my.intent
what is the weather in {location}
(show | tell me) the weather
```

## Typed Slots

A slot may declare a type: `{number:amount}` names the slot `amount` and asks
the engine for a number. The registered types are `number`, `duration`, `date`
and `color`. The prefix is not part of the slot name — the samples that reach
the engine carry the bare `{amount}`, an unregistered type degrades to an
untyped slot with a warning, and the declared types travel separately in the
registration's `slot_types` map (OVOS-INTENT-4 §6.1). An engine MAY use them to
constrain where the slot matches (OVOS-INTENT-1 §5.6).

Requiring a slot and requiring its type are different things. To require the
slot, list it in `required_slots` on the intent: the engine enforces it, and
the orchestrator backstop rejects a Match whose slot map lacks it
(OVOS-PIPELINE-1 §6.2). The type carries no such guarantee. Neither backstop
consults `data.typed_slots`, and a slot value is never coerced
(OVOS-INTENT-1 §5.3), so `{number:amount}` guarantees a value, not a number:
the engine may bind text no number parser recognized.

That makes the type check the skill's own. `typed_slot()` returns the
normalized value for a slot, and `None` when no typed entry covers what the
engine bound — the handler re-prompts or refuses:

```python
@intent_handler("set.timer.intent")
def handle_set_timer(self, message):
    minutes = self.typed_slot(message, "amount")
    if minutes is None:
        self.speak_dialog("how.many.minutes")
        return
    self.start_timer(minutes)
```

A handler that parses the whole utterance and declares no slot reads the
entries directly instead: `typed_slots(message, "date")` returns every date
the engine found, in span order. The `typed_slots` map carries only types
with at least one entry, so an empty list means no date is available,
whatever the cause.

## Required Keywords

A `.required` file anchors an intent to words the utterance must contain
(OVOS-INTENT-2 §4.5). It pairs by base name with one `.intent` and uses the
slot-free format of a `.blacklist`: expansion `(a|b)` / `[x]` and inline
`<name>` vocabulary references, no `{slot}`. The skill expands every line and
sends the union as `required_keywords` on the intent's registration
(OVOS-INTENT-4 §6.1). An engine rejects the intent for an utterance in which no
keyword occurs as a contiguous run of whole words (OVOS-INTENT-3 §5.6).

Use it when an engine that scores by meaning would match the same question
about something else. An intent about one named person lists that person's
name forms, so the same question about another person does not match:

```
# confucius_lifespan.required
confucius
(kong fuzi|kongzi)
```

Each locale lists its own name forms. A locale without the file has no
keyword requirement.

## Entity Files (Padatious)

One example value per line. An `.entity` file fills a `{slot}` named by a `.intent` template:

```
# game.entity
chess
poker
solitaire
```

Every `.entity` file shipped under a skill's locale resources is registered
automatically the first time that language's resources are loaded - there is
no need to call `register_entity_file()` explicitly, and every file is
registered regardless of whether a `.intent` in the skill actually names a
matching slot. This can be turned off in `mycroft.conf`:

```json
{"skills": {"auto_register_entity_files": false}}
```

**Padatious version hazard:** on `ovos-padatious` >= 2.0.3a1, a registered
entity is a *hint* - the matcher still accepts values outside the registered
sample set, just with a slightly different confidence score. On older
matchers (<= 2.0.2a1), registering an entity closes the vocabulary for that
slot - values not in the sample set stop matching entirely. If a deployment
is pinned to an older `ovos-padatious`, either upgrade it alongside this
package or set `auto_register_entity_files` to `false` above to avoid
narrowing slots that previously matched anything.

## Language Fallback

When a resource is not found for the exact `lang`, the skill falls back to dialects of the same language. For example, if `en-AU` is requested but only `en-US` resources exist, `en-US` is used.

## Loading Resources Manually

```python
# Get the LocaleResources of this skill (serves every language)
resources = self.load_lang()
resources.load_vocabulary("hello", "es-ES")        # language per call

# Find a specific file
path = self.find_resource("my.dialog", "dialog")
path = self.find_resource("hello.mp3", "snd")
```

## SkillResources API

The deprecated `SkillResources` is returned by `self.resources`; `self.load_lang()` returns a `LocaleResources`:

```python
# Render a dialog (returns a string, does not speak)
text = self.resources.render_dialog("my.dialog", data={"key": "value"})

# Check if a vocab word matches
matches = self.voc_match("hello there", "hello")  # True

# Load a vocab file into a list
words = self.resources.load_vocabulary_file("my.voc")

# Load a dialog renderer
renderer = self.dialog_renderer
```

## `skill.json` Metadata

Optional file for homescreen integration. Placed at `locale/<lang>/skill.json`:

```json
{
  "name": "My Skill",
  "description": "Does something useful",
  "examples": [
    "what is the weather",
    "tell me the weather in Paris"
  ]
}
```

These examples are emitted to the homescreen as `homescreen.register.examples` on skill startup.

## Spec conformance — OVOS-INTENT-2

Skill locale resource loading is delegated to `ovos_spec_tools.LocaleResources`.
`OVOSSkill` builds one `LocaleResources` per resource root (cached on
`_locale_resources` / `load_lang`) and uses it for dialog rendering
(`render_dialog` → `ovos_spec_tools.render`), vocab lookup (`voc_match`,
`voc_list` → `LocaleResources.voc_list`), and resource discovery
(`find_resource` → `LocaleResources.find`). Language matching and template
expansion come from the spec primitives (`closest_lang` / `standardize_lang`,
`expand`).

The legacy `SkillResources`, `ResourceFile`, `ResourceType`, and the related
module-level helpers in `ovos_workshop/resource_files.py` are kept only as
deprecated shims. The legacy `OVOSSkill` resource surface (`resources`,
`dialog_renderer`, `find_resource`, …) is preserved on the
`_LegacyResourcesMixin` deprecation mixin, which emits `@deprecated` warnings and
forwards to the spec API. New code should construct `ovos_spec_tools.LocaleResources`
directly.

---
[← filesystem](filesystem.md) · [Home](index.md) · [settings →](settings.md)
