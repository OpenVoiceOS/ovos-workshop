# Translated skills

<!-- agent-hint
covers: UniversalSkill, UniversalFallback, what they translate, limits
source: ovos_workshop/skills/auto_translatable.py
generated: no
verify: python3 docs/check_examples.py
see: skill-classes.md
-->

This page describes skills that write their logic in one language and use a
translation plugin for the other languages. The `translator` and
`lang_detector` plugins come from the configuration.

## UniversalSkill

<!-- check: signatures ovos_workshop/skills/auto_translatable.py UniversalSkill -->
| Method |
|---|
| `__init__(internal_language=None, translate_tags=True, autodetect=False, translate_keys=None, *args, **kwargs)` |
| `translate_utterance(text, target_lang, sauce_lang=None)` |
| `translate_message(message)` |
| `speak(utterance, *args, **kwargs)` |
| `detect_language(utterance)` |
| `create_universal_handler(handler)` |

Set `internal_language` to the language of your code. Without it, the class
uses the `lang` of the configuration.

The class translates the input of these handlers into `internal_language`:

- intent handlers that the class registers
- the converse request, when the skill is also a `ConversationalSkill`

It translates the message keys `utterance` and `utterances`. With
`translate_tags`, it also translates the `__tags__` values.
`translate_keys` replaces the list of keys. With `autodetect=True`, the class
detects the source language of each text. Common query phrases are not
translated.

Pass a reply in `internal_language` to `speak`. If the session uses another
language, the skill translates the reply into that language. With
`autodetect=True`, the detected language is the source of the translation.
When the skill translates a reply, the `speak` message carries the original
and translated text in `meta["translation_data"]`.

```python
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills.auto_translatable import UniversalSkill


class CityNames(UniversalSkill):
    def __init__(self, *args, **kwargs):
        super().__init__(internal_language="en-US", *args, **kwargs)

    @intent_handler("city.intent")
    def handle_city(self, message):
        self.log.info(message.data["utterance"])
```

## UniversalFallback

`UniversalFallback` adds the same translation to a fallback skill. It passes
the skill and the message to the handler. A method of the skill as handler
thus gets one argument too many, and the call fails
([issue #851](https://github.com/OpenVoiceOS/ovos-workshop/issues/851)).
Register a function that takes `(skill, message)`. You must implement
`can_answer`.

```python
from ovos_workshop.skills.auto_translatable import UniversalFallback


def answer(skill, message):
    skill.log.info(message.data["utterances"])
    return False


class LogFallback(UniversalFallback):
    def initialize(self):
        self.register_fallback(answer, 95)

    def can_answer(self, message):
        return True
```

## Limits

- The resource files load in the language of the session, not in
  `internal_language`. Ship the files for each language that the skill serves.
- `translate_utterance` compares the base code of the source with the full
  target code. A target such as `en-US` gets a translation call from English
  too.

---
[← Prev](game-skill.md) · [Home](index.md) · [Next →](skill-api.md)
