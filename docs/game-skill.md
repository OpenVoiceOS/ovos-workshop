# Game skills

<!-- agent-hint
covers: OVOSGameSkill, ConversationalGameSkill, hooks, save and stop, limits
source: ovos_workshop/skills/game_skill.py
generated: no
verify: python3 docs/check_examples.py
see: intent-layers.md, skill-classes.md
-->

This page describes the two base classes for voice games. The OCP pipeline
starts a game when the user asks to play it. The class then marks the game as
playing and calls `on_play_game`.

## OVOSGameSkill

The constructor needs `skill_voc_filename`, the name of a `.voc` file with the
names of the game. `skill_icon` and `game_image` are optional.

<!-- check: signatures ovos_workshop/skills/game_skill.py OVOSGameSkill -->
| Method | Purpose |
|---|---|
| `on_play_game()` | Start the game |
| `on_pause_game()` | Pause the game |
| `on_resume_game()` | Continue the game |
| `on_stop_game()` | Clean up after the game stops |
| `on_save_game()` | Save the game |
| `on_load_game()` | Load a saved game |
| `stop_game()` | Stop the game from the code of the skill |
| `calc_intent(utterance, lang, timeout=1.0)` | Ask which intent matches a sentence |

Your class must implement the `on_` methods. The library does not call
`on_save_game` or `on_load_game` for this class.

## ConversationalGameSkill

This class also reads each utterance while the game runs. It adds these methods.

<!-- check: signatures ovos_workshop/skills/game_skill.py ConversationalGameSkill -->
| Method | Purpose |
|---|---|
| `on_game_command(utterance, lang)` | Handle a sentence that no intent of the game matches |
| `on_abandon_game()` | React when the intent service deactivates the game |
| `skill_will_trigger(utterance, lang, skill_id=None, timeout=0.8)` | Say if an intent of a skill matches |

You must implement `on_play_game`, `on_stop_game` and `on_game_command`. The
class has defaults for pause, resume, save and load.

`can_converse` returns `True` while the game runs and is not paused, unless an
intent of the skill matches the sentence. Then `converse` sends the sentence to
`on_game_command`.

The default save and load methods speak `cant_save_game` and `cant_load_game`.
The skill must ship these dialogs, and `game_pause` and `game_unpause` for
pause messages. See [Resource files](resource-files.md).

## Settings

<!-- check: defaults ovos_workshop/skills/game_skill.py -->
| Key | Default | Effect |
|---|---|---|
| `auto_save` | `False` | Call `on_save_game` before each move and on stop |
| `pause_dialog` | `False` | Speak on pause and resume |

`auto_save` has an effect only when the skill overrides `on_save_game`. No
library code calls `on_load_game`. Add an intent that calls it.

## Stop

The game classes override `stop`. Thus your game must also define `can_stop`.
Without it, the game does not answer the stop question of the pipeline.

## Example

```python
import random

from ovos_workshop.skills.game_skill import ConversationalGameSkill


class GuessNumberSkill(ConversationalGameSkill):
    def __init__(self, *args, **kwargs):
        super().__init__("guess_number", *args, **kwargs)

    def on_play_game(self):
        self.number = random.randint(1, 10)
        self.speak_dialog("start")

    def on_stop_game(self):
        self.speak_dialog("end")

    def on_game_command(self, utterance, lang):
        if str(self.number) in utterance.split():
            self.speak_dialog("correct")
            self.stop_game()
        else:
            self.speak_dialog("try_again")

    def can_stop(self, message):
        return self.is_playing
```

The skill needs `guess_number.voc` and the dialogs `start`, `end`, `correct`
and `try_again`.

## Limits

The playing state and the pause state are one for all sessions. The default
`on_pause_game` and `on_resume_game` return nothing. Thus the skill sends no
player state to OCP after a pause or a resume.

- A game gets no sentence directly after it starts, until one of its intents
  runs ([issue 837](https://github.com/OpenVoiceOS/ovos-workshop/issues/837),
  [issue 845](https://github.com/OpenVoiceOS/ovos-workshop/issues/845)).
- A game can take "pause" as a move
  ([issue 833](https://github.com/OpenVoiceOS/ovos-workshop/issues/833)).
- A paused game still answers its layer intents
  ([issue 834](https://github.com/OpenVoiceOS/ovos-workshop/issues/834)).

---
[← Prev](intent-layers.md) · [Home](index.md) · [Next →](auto-translatable.md)
