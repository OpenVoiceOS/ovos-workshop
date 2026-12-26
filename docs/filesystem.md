# Files

<!-- agent-hint
covers: the data folder of a skill and FileSystemAccess
source: ovos_workshop/filesystem.py, ovos_workshop/skills/ovos.py
generated: no
verify: python3 docs/check_examples.py
see: settings.md
-->

This page describes `self.file_system`, the place for the data files of a
skill.

The folder is `~/.local/share/mycroft/filesystem/skills/<skill_id>/`. The base
folder follows the XDG variables and the OpenVoiceOS configuration folder name.
The library makes the folder on first use. It moves a folder of the same name
from `~/.mycroft/` to this place when the new folder does not exist.

<!-- check: signatures ovos_workshop/filesystem.py FileSystemAccess -->
| Method | Effect |
|---|---|
| `open(filename, mode)` | Open a file in the folder |
| `exists(filename)` | Say if a file is in the folder |

```python
from ovos_workshop.skills.ovos import OVOSSkill


class NoteSkill(OVOSSkill):
    def add_note(self, text):
        with self.file_system.open("notes.txt", "a") as f:
            f.write(text + "\n")
```

`FileSystemAccess` joins `filename` to the folder and does not check the
result. Do not pass a name from user input without a check.

---
[← Prev](settings.md) · [Home](index.md) · [Next →](scheduled-events.md)
