# Speak and ask

<!-- agent-hint
covers: speak, play_audio, get_response, ask_yesno, ask_selection, vocabulary matches, typed slots
source: ovos_workshop/skills/ovos.py
generated: no
verify: python3 docs/check_examples.py
see: resource-files.md, settings.md
-->

This page describes how a skill talks to the user and reads the answer.

## Speech

<!-- check: signatures ovos_workshop/skills/ovos.py OVOSSkill -->
| Method | Effect |
|---|---|
| `speak(utterance, expect_response=False, wait=False, meta=None)` | Send text to speech |
| `speak_dialog(key, data=None, expect_response=False, wait=False, render_callback=None)` | Speak one line of a `.dialog` file |
| `play_audio(filename, instant=False, wait=False)` | Play a sound file |
| `acknowledge()` | Play the acknowledge sound of the configuration |

`speak` emits `ovos.utterance.speak` with the text and the language. With
`wait=True`, the method waits up to 15 seconds for the end of speech. An
integer sets the number of seconds. For `play_audio`, `wait=True` waits up to
30 seconds.

`expect_response=True` puts the `expect_response` key in the message. It does
not set the `listen` key
([issue 819](https://github.com/OpenVoiceOS/ovos-workshop/issues/819)).

## Ask a question

<!-- check: signatures ovos_workshop/skills/ovos.py OVOSSkill -->
| Method | Returns |
|---|---|
| `get_response(dialog='', data=None, validator=None, on_fail=None, num_retries=-1, message=None, wait=True)` | The answer, or `None` |
| `ask_yesno(prompt, data=None)` | `"yes"`, `"no"`, the answer text, or `None` |
| `ask_selection(options, dialog='', data=None, min_conf=0.65, numeric=False, num_retries=-1)` | One of the options, or `None` |

`get_response` speaks the dialog and opens the microphone. Without a dialog, it
only opens the microphone. It waits in the calling thread. Each listen window
lasts `skills.get_response_timeout` seconds, 20 by default. A recording in
progress extends the window.

- The method returns `None` when the user says a word of `cancel.voc`.
- It returns `None` when a stop command ends the wait.
- `num_retries` counts the listen windows without an answer. With `-1`, the
  method listens two times at most.
- When `validator` rejects an answer, the method asks again. `num_retries` does
  not limit that.
- `on_fail` is a dialog name, a text, or a function that returns the text to
  say after a rejected answer.

The package has a `cancel.voc` file for some languages only. The list is in
[Resource files](resource-files.md). In another language, ship your own
`cancel.voc` in the skill.

```python
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills.ovos import OVOSSkill


class OrderSkill(OVOSSkill):
    @intent_handler("order.intent")
    def handle_order(self, message):
        drink = self.ask_selection(["coffee", "tea"], dialog="which_drink")
        if drink and self.ask_yesno("confirm", {"drink": drink}) == "yes":
            self.speak_dialog("ordered", {"drink": drink})
```

`ask_yesno` reads the answer with a yes and no plugin. `ask_selection` speaks
the options first. With `numeric=True`, it says each option with a number. The
number is a word in the language of the skill, or a digit when
[numtag](https://github.com/TigreGotico/numtag) cannot write that language. It
then matches the answer with an option matcher plugin and passes `min_conf` to
that plugin. The [settings](settings.md) or the configuration select the two
plugins. When `options` has one item, the method returns it without a
question.

## Vocabulary matches

<!-- check: signatures ovos_workshop/skills/ovos.py OVOSSkill -->
| Method | Returns |
|---|---|
| `voc_list(voc_filename, lang=None)` | The words of a `.voc` file |
| `voc_match(utt, voc_filename, lang=None, exact=False, ensure_ascii=True)` | `True` when a word is in the text |
| `voc_match_span(utt, voc_filename, lang=None, exact=False, ensure_ascii=True)` | A list of `(entry, start, end)` |
| `remove_voc(utt, voc_filename, lang=None)` | The text without the words |

These methods read one `.voc` file: the file of the user folder, else the file
of the skill, else the file of the package. `voc_match` matches whole words.
Japanese, Chinese and Thai text has no spaces between words, and the match
fails there
([issue 849](https://github.com/OpenVoiceOS/ovos-workshop/issues/849)).

## Typed slots

<!-- check: signatures ovos_workshop/skills/ovos.py OVOSSkill -->
| Method | Returns |
|---|---|
| `typed_slot(message, name)` | The typed value of a slot, or `None` |
| `typed_slots(message, slot_type)` | The entries of one type, ordered by position |

Both methods read `message.data["typed_slots"]`. `ovos-core` fills it when a
typed slots transformer plugin is installed and the `typed_slots_transformers`
section of the configuration names it. The stable release of `ovos-core` does
not have this step. Without the map, `typed_slot` returns `None` and
`typed_slots` returns an empty list.

---
[← Prev](decorators.md) · [Home](index.md) · [Next →](resource-files.md)
