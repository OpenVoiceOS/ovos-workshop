# Permissions

<!-- agent-hint
covers: blocked skills, converse modes, fallback modes
source: ovos_workshop/permissions.py
generated: no
verify: python3 docs/check_examples.py
see: skill-classes.md
-->

This page describes how a user blocks a skill or limits converse and fallback.

## Blocked skills

`skills.blacklisted_skills` in `mycroft.conf` lists the skill ids that do not
load. `ovos_workshop.permissions` changes the list.

<!-- check: signatures ovos_workshop/permissions.py - -->
| Function | Effect |
|---|---|
| `blacklist_skill(skill, config=None)` | Add the id to the list |
| `whitelist_skill(skill, config=None)` | Remove the id from the list |

Each function returns `True` when it changed the list.

## Converse

`ovos-core` reads these keys under `skills.converse`:

- `converse_mode` limits which skills can converse.
- `converse_activation` limits which skills can activate themselves.
- `converse_whitelist` and `converse_blacklist` are the lists for both.
- `converse_priorities` is for the `priority` activation mode.

<!-- check: enum ovos_workshop/permissions.py ConverseMode -->
| `converse_mode` value |
|---|
| `accept_all` |
| `whitelist` |
| `blacklist` |

<!-- check: enum ovos_workshop/permissions.py ConverseActivationMode -->
| `converse_activation` value |
|---|
| `accept_all` |
| `priority` |
| `whitelist` |
| `blacklist` |

## Fallback

`ovos-core` reads `fallback_mode`, `fallback_whitelist` and
`fallback_blacklist` under `skills.fallbacks`.

<!-- check: enum ovos_workshop/permissions.py FallbackMode -->
| `fallback_mode` value |
|---|
| `accept_all` |
| `whitelist` |
| `blacklist` |

The default of each mode is `accept_all`.

---
[← Prev](skill-launcher.md) · [Home](index.md)
