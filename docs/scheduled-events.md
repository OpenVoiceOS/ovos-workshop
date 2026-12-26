# Scheduled events

<!-- agent-hint
covers: scheduling methods, names, time values, behaviour at shutdown
source: ovos_workshop/skills/ovos.py
generated: no
verify: python3 docs/check_examples.py
see: ovos-skill.md
-->

This page describes how a skill runs a handler later or on a period.

<!-- check: signatures ovos_workshop/skills/ovos.py OVOSSkill -->
| Method | Effect |
|---|---|
| `schedule_event(handler, when, data=None, name=None, context=None)` | Run the handler one time |
| `schedule_repeating_event(handler, when, frequency, data=None, name=None, context=None)` | Run the handler each `frequency` seconds |
| `update_scheduled_event(name, data=None)` | Change the data of an event |
| `cancel_scheduled_event(name)` | Cancel an event |
| `get_scheduled_event_status(name)` | Seconds until the next run, or `None` |
| `cancel_all_repeating_events()` | Cancel the repeating events of the skill |

## Time and name

`when` is a number of seconds from this moment, or a `datetime`. A `datetime`
without a timezone is read in the timezone of the configuration. For a
repeating event, `when=None` starts after one period.

Give `name` to each event that you want to cancel. A repeating event whose name
the skill already scheduled is ignored. Cancel it first to replace it.

The methods send the request from a second thread and do not wait. A failure
goes to the log.

`get_scheduled_event_status` waits for the answer. It raises an error when no
scheduler answers. With the older scheduler messages (see below), it also raises
an error for a name that is not scheduled.

```python
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills.ovos import OVOSSkill


class ReminderSkill(OVOSSkill):
    @intent_handler("remind_me.intent")
    def handle_remind(self, message):
        self.schedule_event(self.remind, 60, name="reminder")

    def remind(self, message):
        self.speak_dialog("reminder")
```

## Shutdown and reload

The skill uses a SCHEDULER-1 scheduler when the bus has one. Otherwise it uses
the older scheduler messages.

- With a SCHEDULER-1 scheduler, a repeating event stays when the skill stops. Set
  the class attribute `repeating_schedules_outlive_the_skill` to `False` to
  cancel it at shutdown.
- With the older scheduler, the skill cancels its repeating events at shutdown.

A one-time event can stay in the scheduler after a reload of the skill. The new
instance has no handler for it until the skill schedules the name again
([issue 832](https://github.com/OpenVoiceOS/ovos-workshop/issues/832)).

---
[← Prev](filesystem.md) · [Home](index.md) · [Next →](intent-layers.md)
