# Changelog

## [9.10.23a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.23a2) (2026-12-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.23a1...9.10.23a2)

**Merged pull requests:**

- docs: rewrite the README and add a docs folder [\#852](https://github.com/OpenVoiceOS/ovos-workshop/pull/852) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.23a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.23a1) (2026-12-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.22a1...9.10.23a1)

**Closed issues:**

- A repeating schedule runs its handler twice when the scheduler repeats a fire \(SCHEDULER-1 §5.1\) [\#818](https://github.com/OpenVoiceOS/ovos-workshop/issues/818)

**Merged pull requests:**

- fix: require the ovos-utils release that does not use langcodes [\#827](https://github.com/OpenVoiceOS/ovos-workshop/pull/827) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.22a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.22a1) (2026-12-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.21a4...9.10.22a1)

**Merged pull requests:**

- fix: one failing OCP search handler no longer silences the skill [\#825](https://github.com/OpenVoiceOS/ovos-workshop/pull/825) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.21a4](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.21a4) (2026-12-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.21a3...9.10.21a4)

**Merged pull requests:**

- chore: drop the unused langcodes requirement [\#821](https://github.com/OpenVoiceOS/ovos-workshop/pull/821) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.21a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.21a3) (2026-12-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.21a2...9.10.21a3)

## [9.10.21a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.21a2) (2026-12-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.21a1...9.10.21a2)

**Merged pull requests:**

- test: strict xfail for the second speech stop of send\_stop\_signal \(\#778\) [\#817](https://github.com/OpenVoiceOS/ovos-workshop/pull/817) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- translate\(da-DK\): vouch for no\_media\_available [\#812](https://github.com/OpenVoiceOS/ovos-workshop/pull/812) ([andlo](https://github.com/andlo))

## [9.10.21a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.21a1) (2026-12-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.20a1...9.10.21a1)

**Merged pull requests:**

- fix: use meteorjson, the patched fork of orjson [\#813](https://github.com/OpenVoiceOS/ovos-workshop/pull/813) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.20a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.20a1) (2026-12-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.19a2...9.10.20a1)

**Fixed bugs:**

- A game started through OCP gets no command until one of its intents runs [\#789](https://github.com/OpenVoiceOS/ovos-workshop/issues/789)

**Closed issues:**

- OVOSCommonPlaybackSkill runs the pause and resume handlers of a skill that plays nothing [\#809](https://github.com/OpenVoiceOS/ovos-workshop/issues/809)

**Merged pull requests:**

- fix: a skill that plays nothing ignores a delegated pause or resume [\#810](https://github.com/OpenVoiceOS/ovos-workshop/pull/810) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.19a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.19a2) (2026-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.19a1...9.10.19a2)

## [9.10.19a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.19a1) (2026-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.18a1...9.10.19a1)

## [9.10.18a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.18a1) (2026-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.17a1...9.10.18a1)

**Fixed bugs:**

- get\_response opens the response window one time, so a re-prompt after response\_timeout loses the answer \(OVOS-CONVERSE-1 §5.2\) [\#804](https://github.com/OpenVoiceOS/ovos-workshop/issues/804)

**Merged pull requests:**

- fix: get\_response opens a fresh response window for each prompt \(OVOS-CONVERSE-1 §5.2\) [\#805](https://github.com/OpenVoiceOS/ovos-workshop/pull/805) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- ci: release on a merged fork pull request too \(pull\_request\_target\) [\#758](https://github.com/OpenVoiceOS/ovos-workshop/pull/758) ([goldyfruit](https://github.com/goldyfruit))

## [9.10.17a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.17a1) (2026-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.16a1...9.10.17a1)

**Merged pull requests:**

- fix: get\_response waits in the calling thread, on an Event per session [\#802](https://github.com/OpenVoiceOS/ovos-workshop/pull/802) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.16a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.16a1) (2026-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.15a1...9.10.16a1)

**Merged pull requests:**

- fix: no upper bound on our own packages [\#800](https://github.com/OpenVoiceOS/ovos-workshop/pull/800) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.15a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.15a1) (2026-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.14a3...9.10.15a1)

**Fixed bugs:**

- A skill ignores ovos.stop when the legacy mirror is off [\#792](https://github.com/OpenVoiceOS/ovos-workshop/issues/792)

**Merged pull requests:**

- fix: a skill binds the stop broadcast and the record events on the spec topics [\#798](https://github.com/OpenVoiceOS/ovos-workshop/pull/798) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.14a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.14a3) (2026-12-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.14a2...9.10.14a3)

**Merged pull requests:**

- test: a blacklisted plugin skill is not instantiated [\#796](https://github.com/OpenVoiceOS/ovos-workshop/pull/796) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.14a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.14a2) (2026-12-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.14a1...9.10.14a2)

**Merged pull requests:**

- test: the blacklist test fails when the blacklist check is off [\#794](https://github.com/OpenVoiceOS/ovos-workshop/pull/794) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.14a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.14a1) (2026-12-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.13a1...9.10.14a1)

**Fixed bugs:**

- stop\(\) runs twice for a targeted stop of a killable handler [\#785](https://github.com/OpenVoiceOS/ovos-workshop/issues/785)

**Merged pull requests:**

- fix: stop\(\) runs once when a stop kills a killable handler [\#791](https://github.com/OpenVoiceOS/ovos-workshop/pull/791) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.13a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.13a1) (2026-12-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.12a1...9.10.13a1)

**Merged pull requests:**

- fix: deprecate PassiveSkill [\#788](https://github.com/OpenVoiceOS/ovos-workshop/pull/788) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.12a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.12a1) (2026-12-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.11a1...9.10.12a1)

**Merged pull requests:**

- fix: accept ovos-number-parser 1.x [\#784](https://github.com/OpenVoiceOS/ovos-workshop/pull/784) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.11a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.11a1) (2026-12-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.10a2...9.10.11a1)

**Merged pull requests:**

- fix: no speech stop from a killable handler that a stop killed [\#783](https://github.com/OpenVoiceOS/ovos-workshop/pull/783) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.10a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.10a2) (2026-12-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.10a1...9.10.10a2)

**Merged pull requests:**

- ci: run test/end2end on pull requests [\#780](https://github.com/OpenVoiceOS/ovos-workshop/pull/780) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.10a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.10a1) (2026-12-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.9a1...9.10.10a1)

**Merged pull requests:**

- fix\(test\): raise the ovoscope floor of the test extra so Run CodeCov installs a working version [\#777](https://github.com/OpenVoiceOS/ovos-workshop/pull/777) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.9a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.9a1) (2026-12-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.8a1...9.10.9a1)

**Merged pull requests:**

- fix: fallback\_handler stays callable after the submodule import; tests independent of their order [\#775](https://github.com/OpenVoiceOS/ovos-workshop/pull/775) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.8a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.8a1) (2026-12-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.7a1...9.10.8a1)

**Merged pull requests:**

- fix: OCP keyword deregistration and CSV loading, unique secondary\_langs [\#773](https://github.com/OpenVoiceOS/ovos-workshop/pull/773) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.7a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.7a1) (2026-12-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.6a1...9.10.7a1)

**Closed issues:**

- The converse\_handler decorator has no effect [\#756](https://github.com/OpenVoiceOS/ovos-workshop/issues/756)
- ConversationalGameSkill and PassiveSkill never receive converse [\#748](https://github.com/OpenVoiceOS/ovos-workshop/issues/748)

**Merged pull requests:**

- fix: converse for ConversationalGameSkill, PassiveSkill and converse\_handler [\#771](https://github.com/OpenVoiceOS/ovos-workshop/pull/771) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.6a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.6a1) (2026-12-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.5a1...9.10.6a1)

**Closed issues:**

- ConversationalSkill.activate reads converse.timeout instead of skills.converse.timeout [\#749](https://github.com/OpenVoiceOS/ovos-workshop/issues/749)
- settings2meta gives a boolean setting both a checkbox and a number field [\#747](https://github.com/OpenVoiceOS/ovos-workshop/issues/747)
- User resource overrides replace the whole dialog set and ignore the language for vocab [\#746](https://github.com/OpenVoiceOS/ovos-workshop/issues/746)
- UniversalSkill: decorated intents crash at load, and translate\_tags raises KeyError without \_\_tags\_\_ [\#745](https://github.com/OpenVoiceOS/ovos-workshop/issues/745)

**Merged pull requests:**

- fix: workshop \#745 \#746 \#747 \#749 \(UniversalSkill, user overrides, settings2meta, converse timeout\) [\#768](https://github.com/OpenVoiceOS/ovos-workshop/pull/768) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.5a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.5a1) (2026-12-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.4a4...9.10.5a1)

**Closed issues:**

- fix: secondary\_langs does not filter core\_lang when the config value is not standardized [\#764](https://github.com/OpenVoiceOS/ovos-workshop/issues/764)
- fix: OVOSSkill.remove\_voc does not escape vocabulary entries [\#763](https://github.com/OpenVoiceOS/ovos-workshop/issues/763)
- fix: register\_template stores the .intent suffix that get\_intent and remove\_intent strip [\#762](https://github.com/OpenVoiceOS/ovos-workshop/issues/762)

**Merged pull requests:**

- fix: canonical template key, literal remove\_voc, standardized secondary\_langs [\#767](https://github.com/OpenVoiceOS/ovos-workshop/pull/767) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.4a4](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.4a4) (2026-12-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.4a3...9.10.4a4)

**Merged pull requests:**

- docs: correct the version of the voc fix in prerelease quirks [\#765](https://github.com/OpenVoiceOS/ovos-workshop/pull/765) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.4a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.4a3) (2026-12-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.4a2...9.10.4a3)

**Merged pull requests:**

- refactor: shorter docstrings and simpler code [\#760](https://github.com/OpenVoiceOS/ovos-workshop/pull/760) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.4a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.4a2) (2026-12-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.4a1...9.10.4a2)

**Merged pull requests:**

- fix: skip a malformed .voc line in the inline-vocabulary table [\#740](https://github.com/OpenVoiceOS/ovos-workshop/pull/740) ([goldyfruit](https://github.com/goldyfruit))

## [9.10.4a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.4a1) (2026-12-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.3a2...9.10.4a1)

**Merged pull requests:**

- fix: a skill has one fallback handler [\#755](https://github.com/OpenVoiceOS/ovos-workshop/pull/755) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.3a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.3a2) (2026-12-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.3a1...9.10.3a2)

## [9.10.3a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.3a1) (2026-12-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.2a1...9.10.3a1)

**Merged pull requests:**

- fix: ask\_yesno looks up ovos-yes-no-plugin by its real name [\#743](https://github.com/OpenVoiceOS/ovos-workshop/pull/743) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- refactor: simplify decorator lookups and settings watch in OVOSSkill [\#742](https://github.com/OpenVoiceOS/ovos-workshop/pull/742) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.2a1) (2026-12-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.1a2...9.10.2a1)

**Merged pull requests:**

- fix: report a raised fallback handler in the response error field [\#750](https://github.com/OpenVoiceOS/ovos-workshop/pull/750) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.1a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.1a2) (2026-12-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.1a1...9.10.1a2)

**Merged pull requests:**

- test: expect wuu not to match zh [\#744](https://github.com/OpenVoiceOS/ovos-workshop/pull/744) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.1a1) (2026-10-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.10.0a1...9.10.1a1)

**Merged pull requests:**

- fix: ship the workshop dialogs in every locale under spec base names [\#737](https://github.com/OpenVoiceOS/ovos-workshop/pull/737) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.10.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.10.0a1) (2026-10-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.9.0a1...9.10.0a1)

## [9.9.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.9.0a1) (2026-10-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.20a7...9.9.0a1)

**Merged pull requests:**

- feat: declare an intent's required slots with its handler [\#734](https://github.com/OpenVoiceOS/ovos-workshop/pull/734) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [9.8.20a7](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.20a7) (2026-10-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.20a6...9.8.20a7)

## [9.8.20a6](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.20a6) (2026-10-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.20a5...9.8.20a6)

## [9.8.20a5](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.20a5) (2026-10-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.20a4...9.8.20a5)

## [9.8.20a4](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.20a4) (2026-10-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.20a3...9.8.20a4)

**Merged pull requests:**

- translate\(gl-ES\): update cant\_load\_game.dialog [\#724](https://github.com/OpenVoiceOS/ovos-workshop/pull/724) ([ovos-localize[bot]](https://github.com/apps/ovos-localize))
- translate\(gl-ES\): update skill.error.dialog [\#723](https://github.com/OpenVoiceOS/ovos-workshop/pull/723) ([ovos-localize[bot]](https://github.com/apps/ovos-localize))
- translate\(gl-ES\): update cancel.voc [\#722](https://github.com/OpenVoiceOS/ovos-workshop/pull/722) ([ovos-localize[bot]](https://github.com/apps/ovos-localize))

## [9.8.20a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.20a3) (2026-10-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.20a2...9.8.20a3)

**Merged pull requests:**

- translate\(gl-ES\): update cant\_save\_game.dialog [\#725](https://github.com/OpenVoiceOS/ovos-workshop/pull/725) ([ovos-localize[bot]](https://github.com/apps/ovos-localize))

## [9.8.20a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.20a2) (2026-10-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.20a1...9.8.20a2)

**Merged pull requests:**

- translate\(gl-ES\): update game\_unpause.dialog [\#727](https://github.com/OpenVoiceOS/ovos-workshop/pull/727) ([ovos-localize[bot]](https://github.com/apps/ovos-localize))
- translate\(gl-ES\): update game\_pause.dialog [\#726](https://github.com/OpenVoiceOS/ovos-workshop/pull/726) ([ovos-localize[bot]](https://github.com/apps/ovos-localize))

## [9.8.20a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.20a1) (2026-10-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.19a1...9.8.20a1)

## [9.8.19a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.19a1) (2026-10-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.18a1...9.8.19a1)

## [9.8.18a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.18a1) (2026-10-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.17a1...9.8.18a1)

## [9.8.17a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.17a1) (2026-10-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.16a2...9.8.17a1)

## [9.8.16a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.16a2) (2026-10-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.16a1...9.8.16a2)

## [9.8.16a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.16a1) (2026-10-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.15a1...9.8.16a1)

## [9.8.15a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.15a1) (2026-10-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.14a1...9.8.15a1)

## [9.8.14a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.14a1) (2026-10-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.13a1...9.8.14a1)

## [9.8.13a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.13a1) (2026-10-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.12a1...9.8.13a1)

## [9.8.12a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.12a1) (2026-10-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.11a1...9.8.12a1)

## [9.8.11a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.11a1) (2026-10-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.10a1...9.8.11a1)

## [9.8.10a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.10a1) (2026-10-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.9a2...9.8.10a1)

## [9.8.9a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.9a2) (2026-09-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.9a1...9.8.9a2)

## [9.8.9a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.9a1) (2026-09-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.8a2...9.8.9a1)

## [9.8.8a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.8a2) (2026-09-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.8a1...9.8.8a2)

## [9.8.8a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.8a1) (2026-09-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.7a1...9.8.8a1)

## [9.8.7a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.7a1) (2026-09-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.6a3...9.8.7a1)

## [9.8.6a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.6a3) (2026-09-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.6a2...9.8.6a3)

## [9.8.6a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.6a2) (2026-09-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.6a1...9.8.6a2)

## [9.8.6a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.6a1) (2026-09-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.5a15...9.8.6a1)

## [9.8.5a15](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.5a15) (2026-09-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.5a14...9.8.5a15)

## [9.8.5a14](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.5a14) (2026-09-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.5a13...9.8.5a14)

## [9.8.5a13](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.5a13) (2026-09-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.5a12...9.8.5a13)

## [9.8.5a12](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.5a12) (2026-09-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.5a11...9.8.5a12)

## [9.8.5a11](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.5a11) (2026-09-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.5a10...9.8.5a11)

## [9.8.5a10](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.5a10) (2026-09-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.5a9...9.8.5a10)

## [9.8.5a9](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.5a9) (2026-09-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.5a8...9.8.5a9)

## [9.8.5a8](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.5a8) (2026-09-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.5a7...9.8.5a8)

## [9.8.5a7](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.5a7) (2026-09-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.5a6...9.8.5a7)

## [9.8.5a6](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.5a6) (2026-09-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.5a5...9.8.5a6)

## [9.8.5a5](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.5a5) (2026-09-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.5a4...9.8.5a5)

## [9.8.5a4](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.5a4) (2026-09-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.5a3...9.8.5a4)

## [9.8.5a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.5a3) (2026-09-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.5a2...9.8.5a3)

## [9.8.5a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.5a2) (2026-09-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.5a1...9.8.5a2)

## [9.8.5a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.5a1) (2026-09-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.4a2...9.8.5a1)

## [9.8.4a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.4a2) (2026-09-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.4a1...9.8.4a2)

## [9.8.4a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.4a1) (2026-09-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.3a1...9.8.4a1)

## [9.8.3a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.3a1) (2026-09-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.2a2...9.8.3a1)

## [9.8.2a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.2a2) (2026-09-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.2a1...9.8.2a2)

## [9.8.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.2a1) (2026-09-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.1a2...9.8.2a1)

## [9.8.1a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.1a2) (2026-09-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.1a1...9.8.1a2)

## [9.8.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.1a1) (2026-09-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.8.0a1...9.8.1a1)

## [9.8.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.8.0a1) (2026-09-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.7.3a1...9.8.0a1)

## [9.7.3a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.7.3a1) (2026-09-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.7.4a1...9.7.3a1)

## [9.7.4a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.7.4a1) (2026-09-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.7.2a1...9.7.4a1)

## [9.7.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.7.2a1) (2026-09-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.7.1a1...9.7.2a1)

## [9.7.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.7.1a1) (2026-09-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.7.0a2...9.7.1a1)

## [9.7.0a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.7.0a2) (2026-09-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.7.0a1...9.7.0a2)

## [9.7.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.7.0a1) (2026-09-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.6.9a1...9.7.0a1)

## [9.6.9a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.6.9a1) (2026-09-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.6.8a1...9.6.9a1)

## [9.6.8a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.6.8a1) (2026-09-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.6.7a3...9.6.8a1)

## [9.6.7a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.6.7a3) (2026-09-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.6.7a2...9.6.7a3)

## [9.6.7a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.6.7a2) (2026-09-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.6.7a1...9.6.7a2)

## [9.6.7a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.6.7a1) (2026-09-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.6.6a1...9.6.7a1)

## [9.6.6a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.6.6a1) (2026-09-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.6.5a1...9.6.6a1)

## [9.6.5a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.6.5a1) (2026-09-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.6.4a1...9.6.5a1)

## [9.6.4a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.6.4a1) (2026-09-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.6.3a1...9.6.4a1)

## [9.6.3a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.6.3a1) (2026-09-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.6.2a3...9.6.3a1)

## [9.6.2a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.6.2a3) (2026-09-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.6.2a2...9.6.2a3)

## [9.6.2a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.6.2a2) (2026-09-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.6.2a1...9.6.2a2)

## [9.6.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.6.2a1) (2026-09-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.6.1a1...9.6.2a1)

## [9.6.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.6.1a1) (2026-09-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.6.0a3...9.6.1a1)

## [9.6.0a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.6.0a3) (2026-09-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.6.0a2...9.6.0a3)

## [9.6.0a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.6.0a2) (2026-09-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.6.0a1...9.6.0a2)

## [9.6.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.6.0a1) (2026-09-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.5.6a1...9.6.0a1)

## [9.5.6a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.5.6a1) (2026-09-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.5.5a2...9.5.6a1)

## [9.5.5a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.5.5a2) (2026-08-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.5.5a1...9.5.5a2)

## [9.5.5a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.5.5a1) (2026-08-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.5.4a1...9.5.5a1)

## [9.5.4a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.5.4a1) (2026-08-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.5.3a1...9.5.4a1)

## [9.5.3a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.5.3a1) (2026-08-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.5.2a1...9.5.3a1)

## [9.5.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.5.2a1) (2026-08-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.5.1a1...9.5.2a1)

## [9.5.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.5.1a1) (2026-08-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.5.0a2...9.5.1a1)

## [9.5.0a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.5.0a2) (2026-08-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.5.0a1...9.5.0a2)

## [9.5.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.5.0a1) (2026-08-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.4.0a1...9.5.0a1)

## [9.4.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.4.0a1) (2026-08-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.14a1...9.4.0a1)

## [9.3.14a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.14a1) (2026-08-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.13a2...9.3.14a1)

## [9.3.13a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.13a2) (2026-08-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.13a1...9.3.13a2)

## [9.3.13a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.13a1) (2026-08-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.12a1...9.3.13a1)

## [9.3.12a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.12a1) (2026-08-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.11a2...9.3.12a1)

## [9.3.11a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.11a2) (2026-08-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.11a1...9.3.11a2)

## [9.3.11a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.11a1) (2026-08-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.10a1...9.3.11a1)

## [9.3.10a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.10a1) (2026-08-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.9a1...9.3.10a1)

## [9.3.9a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.9a1) (2026-08-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.8a1...9.3.9a1)

## [9.3.8a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.8a1) (2026-08-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.7a1...9.3.8a1)

## [9.3.7a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.7a1) (2026-08-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.6a1...9.3.7a1)

## [9.3.6a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.6a1) (2026-08-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.5a1...9.3.6a1)

## [9.3.5a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.5a1) (2026-08-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.4a2...9.3.5a1)

## [9.3.4a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.4a2) (2026-08-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.4a1...9.3.4a2)

## [9.3.4a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.4a1) (2026-08-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.3a1...9.3.4a1)

## [9.3.3a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.3a1) (2026-08-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.2a2...9.3.3a1)

## [9.3.2a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.2a2) (2026-08-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.2a1...9.3.2a2)

## [9.3.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.2a1) (2026-07-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.1a2...9.3.2a1)

## [9.3.1a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.1a2) (2026-07-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.1a1...9.3.1a2)

## [9.3.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.1a1) (2026-07-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.0a2...9.3.1a1)

## [9.3.0a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.0a2) (2026-07-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.3.0a1...9.3.0a2)

## [9.3.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.3.0a1) (2026-07-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.2.10a1...9.3.0a1)

## [9.2.10a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.2.10a1) (2026-07-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.2.9a1...9.2.10a1)

## [9.2.9a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.2.9a1) (2026-07-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.2.8a1...9.2.9a1)

## [9.2.8a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.2.8a1) (2026-07-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.2.7a1...9.2.8a1)

## [9.2.7a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.2.7a1) (2026-07-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.2.6a2...9.2.7a1)

## [9.2.6a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.2.6a2) (2026-07-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.2.6a1...9.2.6a2)

## [9.2.6a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.2.6a1) (2026-07-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.2.5a1...9.2.6a1)

## [9.2.5a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.2.5a1) (2026-07-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.2.4a1...9.2.5a1)

## [9.2.4a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.2.4a1) (2026-07-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.2.3a1...9.2.4a1)

## [9.2.3a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.2.3a1) (2026-07-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.2.2a1...9.2.3a1)

## [9.2.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.2.2a1) (2026-07-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.2.1a1...9.2.2a1)

## [9.2.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.2.1a1) (2026-07-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.2.0a1...9.2.1a1)

## [9.2.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.2.0a1) (2026-07-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.1.1a1...9.2.0a1)

## [9.1.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.1.1a1) (2026-07-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.1.0a1...9.1.1a1)

## [9.1.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.1.0a1) (2026-07-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.0.4a1...9.1.0a1)

## [9.0.4a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.0.4a1) (2026-07-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.0.3a1...9.0.4a1)

## [9.0.3a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.0.3a1) (2026-07-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.0.2a1...9.0.3a1)

## [9.0.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.0.2a1) (2026-06-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.0.1a5...9.0.2a1)

## [9.0.1a5](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.0.1a5) (2026-06-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.0.1a4...9.0.1a5)

## [9.0.1a4](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.0.1a4) (2026-06-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.0.1a3...9.0.1a4)

## [9.0.1a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.0.1a3) (2026-06-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.0.1a2...9.0.1a3)

## [9.0.1a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.0.1a2) (2026-06-27)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.0.1a1...9.0.1a2)

## [9.0.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.0.1a1) (2026-06-27)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/9.0.0a1...9.0.1a1)

## [9.0.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/9.0.0a1) (2026-06-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/8.3.0a1...9.0.0a1)

## [8.3.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/8.3.0a1) (2026-06-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/8.2.1a1...8.3.0a1)

## [8.2.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/8.2.1a1) (2026-06-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/8.2.0a1...8.2.1a1)

## [8.2.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/8.2.0a1) (2026-04-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/8.1.0a1...8.2.0a1)

## [8.1.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/8.1.0a1) (2026-04-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/8.0.4a3...8.1.0a1)

## [8.0.4a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/8.0.4a3) (2026-04-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/8.0.4a4...8.0.4a3)

## [8.0.4a4](https://github.com/OpenVoiceOS/ovos-workshop/tree/8.0.4a4) (2026-04-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/8.0.4a2...8.0.4a4)

## [8.0.4a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/8.0.4a2) (2026-04-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/8.0.4a1...8.0.4a2)

## [8.0.4a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/8.0.4a1) (2026-04-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/8.0.3a1...8.0.4a1)

## [8.0.3a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/8.0.3a1) (2026-04-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/8.0.2a1...8.0.3a1)

## [8.0.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/8.0.2a1) (2026-04-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/8.0.1a5...8.0.2a1)

## [8.0.1a5](https://github.com/OpenVoiceOS/ovos-workshop/tree/8.0.1a5) (2026-03-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/8.0.1a4...8.0.1a5)

## [8.0.1a4](https://github.com/OpenVoiceOS/ovos-workshop/tree/8.0.1a4) (2025-12-27)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/8.0.1a3...8.0.1a4)

## [8.0.1a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/8.0.1a3) (2025-12-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/8.0.1a2...8.0.1a3)

## [8.0.1a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/8.0.1a2) (2025-12-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/8.0.1a1...8.0.1a2)

## [8.0.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/8.0.1a1) (2025-12-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/8.0.0...8.0.1a1)

## [8.0.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/8.0.0) (2025-11-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.10a1...8.0.0)

## [7.0.10a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.10a1) (2025-11-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.9a1...7.0.10a1)

## [7.0.9a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.9a1) (2025-07-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.8a1...7.0.9a1)

## [7.0.8a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.8a1) (2025-07-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.7a1...7.0.8a1)

## [7.0.7a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.7a1) (2025-06-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.6...7.0.7a1)

## [7.0.6](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.6) (2025-06-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.6a1...7.0.6)

## [7.0.6a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.6a1) (2025-06-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.5...7.0.6a1)

## [7.0.5](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.5) (2025-06-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.5a1...7.0.5)

## [7.0.5a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.5a1) (2025-06-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.4...7.0.5a1)

## [7.0.4](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.4) (2025-06-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.4a1...7.0.4)

## [7.0.4a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.4a1) (2025-06-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.3a1...7.0.4a1)

## [7.0.3a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.3a1) (2025-06-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.2...7.0.3a1)

## [7.0.2](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.2) (2025-06-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.2a1...7.0.2)

## [7.0.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.2a1) (2025-06-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.1...7.0.2a1)

## [7.0.1](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.1) (2025-06-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.1a1...7.0.1)

## [7.0.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.1a1) (2025-06-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.0...7.0.1a1)

## [7.0.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.0) (2025-06-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/7.0.0a1...7.0.0)

## [7.0.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/7.0.0a1) (2025-06-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/6.0.1...7.0.0a1)

## [6.0.1](https://github.com/OpenVoiceOS/ovos-workshop/tree/6.0.1) (2025-06-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/6.0.1a1...6.0.1)

## [6.0.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/6.0.1a1) (2025-06-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/6.0.0...6.0.1a1)

## [6.0.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/6.0.0) (2025-06-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/6.0.0a1...6.0.0)

## [6.0.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/6.0.0a1) (2025-06-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/5.0.1...6.0.0a1)

## [5.0.1](https://github.com/OpenVoiceOS/ovos-workshop/tree/5.0.1) (2025-06-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/5.0.1a1...5.0.1)

## [5.0.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/5.0.1a1) (2025-06-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/5.0.0...5.0.1a1)

## [5.0.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/5.0.0) (2025-06-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/5.0.0a1...5.0.0)

## [5.0.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/5.0.0a1) (2025-06-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/4.0.0...5.0.0a1)

## [4.0.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/4.0.0) (2025-06-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/4.0.0a1...4.0.0)

## [4.0.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/4.0.0a1) (2025-06-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.4.0...4.0.0a1)

## [3.4.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.4.0) (2025-05-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.4.0a1...3.4.0)

## [3.4.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.4.0a1) (2025-04-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.3.6a1...3.4.0a1)

## [3.3.6a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.3.6a1) (2025-02-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.3.5...3.3.6a1)

## [3.3.5](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.3.5) (2025-01-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.3.5a1...3.3.5)

## [3.3.5a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.3.5a1) (2025-01-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.3.4...3.3.5a1)

## [3.3.4](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.3.4) (2025-01-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.3.4a1...3.3.4)

## [3.3.4a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.3.4a1) (2025-01-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.3.3a1...3.3.4a1)

## [3.3.3a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.3.3a1) (2025-01-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.3.2...3.3.3a1)

## [3.3.2](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.3.2) (2025-01-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.3.2a1...3.3.2)

## [3.3.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.3.2a1) (2025-01-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.3.1...3.3.2a1)

## [3.3.1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.3.1) (2025-01-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.3.1a2...3.3.1)

## [3.3.1a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.3.1a2) (2025-01-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.3.1a1...3.3.1a2)

## [3.3.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.3.1a1) (2025-01-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.3.0...3.3.1a1)

## [3.3.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.3.0) (2024-12-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.3.0a1...3.3.0)

## [3.3.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.3.0a1) (2024-12-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.2.2a1...3.3.0a1)

## [3.2.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.2.2a1) (2024-12-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.2.1...3.2.2a1)

## [3.2.1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.2.1) (2024-12-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.2.1a1...3.2.1)

## [3.2.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.2.1a1) (2024-12-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.2.0...3.2.1a1)

## [3.2.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.2.0) (2024-12-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.2.0a1...3.2.0)

## [3.2.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.2.0a1) (2024-12-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.1.3...3.2.0a1)

## [3.1.3](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.1.3) (2024-12-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.1.3a1...3.1.3)

## [3.1.3a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.1.3a1) (2024-12-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.1.2...3.1.3a1)

## [3.1.2](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.1.2) (2024-12-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.1.2a2...3.1.2)

## [3.1.2a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.1.2a2) (2024-12-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.1.2a1...3.1.2a2)

## [3.1.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.1.2a1) (2024-11-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.1.1...3.1.2a1)

## [3.1.1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.1.1) (2024-11-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.1.1a1...3.1.1)

## [3.1.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.1.1a1) (2024-11-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.1.0...3.1.1a1)

## [3.1.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.1.0) (2024-11-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.1.0a1...3.1.0)

## [3.1.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.1.0a1) (2024-11-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.0.1...3.1.0a1)

## [3.0.1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.0.1) (2024-11-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.0.1a1...3.0.1)

## [3.0.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.0.1a1) (2024-11-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.0.0...3.0.1a1)

## [3.0.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.0.0) (2024-11-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/3.0.0a1...3.0.0)

## [3.0.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/3.0.0a1) (2024-11-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.4.4...3.0.0a1)

## [2.4.4](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.4.4) (2024-11-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.4.4a1...2.4.4)

## [2.4.4a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.4.4a1) (2024-11-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.4.3...2.4.4a1)

## [2.4.3](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.4.3) (2024-11-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.4.3a1...2.4.3)

## [2.4.3a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.4.3a1) (2024-11-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.4.2...2.4.3a1)

## [2.4.2](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.4.2) (2024-11-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.4.2a1...2.4.2)

## [2.4.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.4.2a1) (2024-11-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.4.1...2.4.2a1)

## [2.4.1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.4.1) (2024-11-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.4.1a1...2.4.1)

## [2.4.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.4.1a1) (2024-11-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.4.0...2.4.1a1)

## [2.4.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.4.0) (2024-11-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.4.0a1...2.4.0)

## [2.4.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.4.0a1) (2024-11-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.3.2...2.4.0a1)

## [2.3.2](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.3.2) (2024-11-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.3.2a1...2.3.2)

## [2.3.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.3.2a1) (2024-11-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.3.1...2.3.2a1)

## [2.3.1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.3.1) (2024-11-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.3.1a1...2.3.1)

## [2.3.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.3.1a1) (2024-11-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.3.0...2.3.1a1)

## [2.3.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.3.0) (2024-11-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.3.0a1...2.3.0)

## [2.3.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.3.0a1) (2024-11-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.2.3...2.3.0a1)

## [2.2.3](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.2.3) (2024-11-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.2.3a1...2.2.3)

## [2.2.3a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.2.3a1) (2024-11-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.2.2...2.2.3a1)

## [2.2.2](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.2.2) (2024-11-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.2.2a1...2.2.2)

## [2.2.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.2.2a1) (2024-11-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.2.1...2.2.2a1)

## [2.2.1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.2.1) (2024-11-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.2.1a1...2.2.1)

## [2.2.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.2.1a1) (2024-11-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.2.0...2.2.1a1)

## [2.2.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.2.0) (2024-11-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.2.0a1...2.2.0)

## [2.2.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.2.0a1) (2024-11-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.1.0...2.2.0a1)

## [2.1.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.1.0) (2024-11-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.1.0a1...2.1.0)

## [2.1.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.1.0a1) (2024-11-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.0.1...2.1.0a1)

## [2.0.1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.0.1) (2024-11-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.0.1a1...2.0.1)

## [2.0.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.0.1a1) (2024-11-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.0.0...2.0.1a1)

## [2.0.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.0.0) (2024-10-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/2.0.0a1...2.0.0)

## [2.0.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/2.0.0a1) (2024-10-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/1.0.3...2.0.0a1)

## [1.0.3](https://github.com/OpenVoiceOS/ovos-workshop/tree/1.0.3) (2024-10-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/1.0.3a1...1.0.3)

## [1.0.3a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/1.0.3a1) (2024-10-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/1.0.2...1.0.3a1)

## [1.0.2](https://github.com/OpenVoiceOS/ovos-workshop/tree/1.0.2) (2024-10-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/1.0.2a1...1.0.2)

## [1.0.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/1.0.2a1) (2024-10-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/1.0.1...1.0.2a1)

## [1.0.1](https://github.com/OpenVoiceOS/ovos-workshop/tree/1.0.1) (2024-10-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/1.0.1a1...1.0.1)

## [1.0.1a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/1.0.1a1) (2024-10-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/1.0.0...1.0.1a1)

## [1.0.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/1.0.0) (2024-10-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/1.0.0a1...1.0.0)

## [1.0.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/1.0.0a1) (2024-10-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.7...1.0.0a1)

## [0.1.7](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.7) (2024-10-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.7a1...0.1.7)

## [0.1.7a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.7a1) (2024-10-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.6...0.1.7a1)

## [0.1.6](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.6) (2024-10-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.6a1...0.1.6)

## [0.1.6a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.6a1) (2024-10-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.5...0.1.6a1)

## [0.1.5](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.5) (2024-10-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.5a1...0.1.5)

## [0.1.5a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.5a1) (2024-10-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.4...0.1.5a1)

## [0.1.4](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.4) (2024-10-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.4a2...0.1.4)

## [0.1.4a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.4a2) (2024-10-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.4a1...0.1.4a2)

## [0.1.4a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.4a1) (2024-10-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.3...0.1.4a1)

## [0.1.3](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.3) (2024-09-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.3a1...0.1.3)

## [0.1.3a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.3a1) (2024-09-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.2...0.1.3a1)

## [0.1.2](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.2) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.2a1...0.1.2)

## [0.1.2a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.2a1) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.1...0.1.2a1)

## [0.1.1](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.1) (2024-09-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.0a2...0.1.1)

## [0.1.0a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.0a2) (2024-09-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.0a1...0.1.0a2)

## [0.1.0a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.0a1) (2024-09-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.1.0...0.1.0a1)

## [0.1.0](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.1.0) (2024-09-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a48...0.1.0)

## [0.0.16a48](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a48) (2024-08-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a47...0.0.16a48)

## [0.0.16a47](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a47) (2024-07-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a46...0.0.16a47)

## [0.0.16a46](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a46) (2024-07-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a45...0.0.16a46)

## [0.0.16a45](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a45) (2024-07-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a44...0.0.16a45)

## [0.0.16a44](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a44) (2024-07-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a43...0.0.16a44)

## [0.0.16a43](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a43) (2024-07-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a42...0.0.16a43)

## [0.0.16a42](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a42) (2024-06-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a41...0.0.16a42)

## [0.0.16a41](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a41) (2024-06-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a40...0.0.16a41)

## [0.0.16a40](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a40) (2024-06-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a39...0.0.16a40)

## [0.0.16a39](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a39) (2024-06-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a38...0.0.16a39)

## [0.0.16a38](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a38) (2024-06-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a37...0.0.16a38)

## [0.0.16a37](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a37) (2024-06-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a36...0.0.16a37)

## [0.0.16a36](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a36) (2024-06-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a35...0.0.16a36)

## [0.0.16a35](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a35) (2024-06-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a34...0.0.16a35)

## [0.0.16a34](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a34) (2024-06-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a33...0.0.16a34)

## [0.0.16a33](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a33) (2024-06-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a32...0.0.16a33)

## [0.0.16a32](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a32) (2024-06-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a31...0.0.16a32)

## [0.0.16a31](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a31) (2024-05-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a30...0.0.16a31)

## [0.0.16a30](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a30) (2024-05-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a29...0.0.16a30)

## [0.0.16a29](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a29) (2024-05-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a28...0.0.16a29)

## [0.0.16a28](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a28) (2024-05-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a27...0.0.16a28)

## [0.0.16a27](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a27) (2024-05-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a26...0.0.16a27)

## [0.0.16a26](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a26) (2024-05-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a25...0.0.16a26)

## [0.0.16a25](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a25) (2024-04-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a24...0.0.16a25)

## [0.0.16a24](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a24) (2024-04-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a23...0.0.16a24)

## [0.0.16a23](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a23) (2024-03-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a22...0.0.16a23)

## [0.0.16a22](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a22) (2024-03-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a21...0.0.16a22)

## [0.0.16a21](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a21) (2024-03-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a20...0.0.16a21)

## [0.0.16a20](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a20) (2024-03-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a19...0.0.16a20)

## [0.0.16a19](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a19) (2024-03-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a18...0.0.16a19)

## [0.0.16a18](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a18) (2024-03-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a17...0.0.16a18)

## [0.0.16a17](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a17) (2024-02-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a16...0.0.16a17)

## [0.0.16a16](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a16) (2024-02-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a15...0.0.16a16)

## [0.0.16a15](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a15) (2024-02-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a14...0.0.16a15)

## [0.0.16a14](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a14) (2024-02-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a13...0.0.16a14)

## [0.0.16a13](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a13) (2024-01-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a12...0.0.16a13)

## [0.0.16a12](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a12) (2024-01-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a11...0.0.16a12)

## [0.0.16a11](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a11) (2024-01-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a10...0.0.16a11)

## [0.0.16a10](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a10) (2024-01-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a9...0.0.16a10)

## [0.0.16a9](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a9) (2024-01-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a8...0.0.16a9)

## [0.0.16a8](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a8) (2024-01-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a7...0.0.16a8)

## [0.0.16a7](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a7) (2024-01-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a6...0.0.16a7)

## [0.0.16a6](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a6) (2024-01-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a5...0.0.16a6)

## [0.0.16a5](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a5) (2024-01-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a4...0.0.16a5)

## [0.0.16a4](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a4) (2024-01-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a3...0.0.16a4)

## [0.0.16a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a3) (2024-01-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a2...0.0.16a3)

## [0.0.16a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a2) (2023-12-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.16a1...0.0.16a2)

## [0.0.16a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.16a1) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.15a6...0.0.16a1)

## [0.0.15a6](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.15a6) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.15...0.0.15a6)

## [0.0.15](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.15) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.15a5...0.0.15)

## [0.0.15a5](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.15a5) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.15a4...0.0.15a5)

## [0.0.15a4](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.15a4) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.15a3...0.0.15a4)

## [0.0.15a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.15a3) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.15a2...0.0.15a3)

## [0.0.15a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.15a2) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.15a1...0.0.15a2)

## [0.0.15a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.15a1) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.14...0.0.15a1)

## [0.0.14](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.14) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.14a1...0.0.14)

## [0.0.14a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.14a1) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a24...0.0.14a1)

## [0.0.13a24](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a24) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a23...0.0.13a24)

## [0.0.13a23](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a23) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a22...0.0.13a23)

## [0.0.13a22](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a22) (2023-12-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a21...0.0.13a22)

## [0.0.13a21](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a21) (2023-12-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a20...0.0.13a21)

## [0.0.13a20](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a20) (2023-11-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a19...0.0.13a20)

## [0.0.13a19](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a19) (2023-11-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a18...0.0.13a19)

## [0.0.13a18](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a18) (2023-11-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a17...0.0.13a18)

## [0.0.13a17](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a17) (2023-10-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a16...0.0.13a17)

## [0.0.13a16](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a16) (2023-10-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a15...0.0.13a16)

## [0.0.13a15](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a15) (2023-10-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a14...0.0.13a15)

## [0.0.13a14](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a14) (2023-10-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a13...0.0.13a14)

## [0.0.13a13](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a13) (2023-10-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a12...0.0.13a13)

## [0.0.13a12](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a12) (2023-10-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a11...0.0.13a12)

## [0.0.13a11](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a11) (2023-10-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a10...0.0.13a11)

## [0.0.13a10](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a10) (2023-10-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a9...0.0.13a10)

## [0.0.13a9](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a9) (2023-10-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a8...0.0.13a9)

## [0.0.13a8](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a8) (2023-10-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a7...0.0.13a8)

## [0.0.13a7](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a7) (2023-09-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a6...0.0.13a7)

## [0.0.13a6](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a6) (2023-09-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a5...0.0.13a6)

## [0.0.13a5](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a5) (2023-09-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a4...0.0.13a5)

## [0.0.13a4](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a4) (2023-09-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a3...0.0.13a4)

## [0.0.13a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a3) (2023-09-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a2...0.0.13a3)

## [0.0.13a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a2) (2023-09-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.13a1...0.0.13a2)

## [0.0.13a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.13a1) (2023-09-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.12...0.0.13a1)

## [0.0.12](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.12) (2023-07-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.12a50...0.0.12)

## [0.0.12a50](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.12a50) (2023-07-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/0.0.12a49...0.0.12a50)

## [0.0.12a49](https://github.com/OpenVoiceOS/ovos-workshop/tree/0.0.12a49) (2023-07-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a48...0.0.12a49)

## [V0.0.12a48](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a48) (2023-07-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a47...V0.0.12a48)

## [V0.0.12a47](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a47) (2023-07-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a46...V0.0.12a47)

## [V0.0.12a46](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a46) (2023-07-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a45...V0.0.12a46)

## [V0.0.12a45](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a45) (2023-07-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a44...V0.0.12a45)

## [V0.0.12a44](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a44) (2023-07-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a43...V0.0.12a44)

## [V0.0.12a43](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a43) (2023-07-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a42...V0.0.12a43)

## [V0.0.12a42](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a42) (2023-07-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a41...V0.0.12a42)

## [V0.0.12a41](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a41) (2023-07-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a40...V0.0.12a41)

## [V0.0.12a40](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a40) (2023-07-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a39...V0.0.12a40)

## [V0.0.12a39](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a39) (2023-07-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a38...V0.0.12a39)

## [V0.0.12a38](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a38) (2023-07-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a37...V0.0.12a38)

## [V0.0.12a37](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a37) (2023-07-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a36...V0.0.12a37)

## [V0.0.12a36](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a36) (2023-07-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a35...V0.0.12a36)

## [V0.0.12a35](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a35) (2023-07-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a34...V0.0.12a35)

## [V0.0.12a34](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a34) (2023-07-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a33...V0.0.12a34)

## [V0.0.12a33](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a33) (2023-07-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a32...V0.0.12a33)

## [V0.0.12a32](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a32) (2023-06-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a31...V0.0.12a32)

## [V0.0.12a31](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a31) (2023-06-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a30...V0.0.12a31)

## [V0.0.12a30](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a30) (2023-06-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a29...V0.0.12a30)

## [V0.0.12a29](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a29) (2023-06-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a28...V0.0.12a29)

## [V0.0.12a28](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a28) (2023-06-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a27...V0.0.12a28)

## [V0.0.12a27](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a27) (2023-05-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a26...V0.0.12a27)

## [V0.0.12a26](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a26) (2023-05-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a25...V0.0.12a26)

## [V0.0.12a25](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a25) (2023-05-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a24...V0.0.12a25)

## [V0.0.12a24](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a24) (2023-05-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a23...V0.0.12a24)

## [V0.0.12a23](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a23) (2023-04-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a22...V0.0.12a23)

## [V0.0.12a22](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a22) (2023-04-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a21...V0.0.12a22)

## [V0.0.12a21](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a21) (2023-04-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a20...V0.0.12a21)

## [V0.0.12a20](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a20) (2023-04-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a19...V0.0.12a20)

## [V0.0.12a19](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a19) (2023-04-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a18...V0.0.12a19)

## [V0.0.12a18](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a18) (2023-04-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a17...V0.0.12a18)

## [V0.0.12a17](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a17) (2023-04-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a16...V0.0.12a17)

## [V0.0.12a16](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a16) (2023-04-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a15...V0.0.12a16)

## [V0.0.12a15](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a15) (2023-04-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a14...V0.0.12a15)

## [V0.0.12a14](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a14) (2023-04-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a13...V0.0.12a14)

## [V0.0.12a13](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a13) (2023-04-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a12...V0.0.12a13)

## [V0.0.12a12](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a12) (2023-04-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a11...V0.0.12a12)

## [V0.0.12a11](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a11) (2023-04-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a10...V0.0.12a11)

## [V0.0.12a10](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a10) (2023-04-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a9...V0.0.12a10)

## [V0.0.12a9](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a9) (2023-04-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a8...V0.0.12a9)

## [V0.0.12a8](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a8) (2023-04-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a7...V0.0.12a8)

## [V0.0.12a7](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a7) (2023-04-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a6...V0.0.12a7)

## [V0.0.12a6](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a6) (2023-04-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a5...V0.0.12a6)

## [V0.0.12a5](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a5) (2023-04-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a4...V0.0.12a5)

## [V0.0.12a4](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a4) (2023-04-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a3...V0.0.12a4)

## [V0.0.12a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a3) (2023-04-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a2...V0.0.12a3)

## [V0.0.12a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a2) (2023-03-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.12a1...V0.0.12a2)

## [V0.0.12a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.12a1) (2023-03-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.11...V0.0.12a1)

## [V0.0.11](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.11) (2023-02-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.11a6...V0.0.11)

## [V0.0.11a6](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.11a6) (2023-02-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.11a5...V0.0.11a6)

## [V0.0.11a5](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.11a5) (2023-02-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.11a4...V0.0.11a5)

## [V0.0.11a4](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.11a4) (2023-02-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.11a3...V0.0.11a4)

## [V0.0.11a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.11a3) (2023-02-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.11a2...V0.0.11a3)

## [V0.0.11a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.11a2) (2023-01-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.11a1...V0.0.11a2)

## [V0.0.11a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.11a1) (2023-01-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.10...V0.0.11a1)

## [V0.0.10](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.10) (2023-01-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.10a6...V0.0.10)

## [V0.0.10a6](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.10a6) (2023-01-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.10a5...V0.0.10a6)

## [V0.0.10a5](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.10a5) (2023-01-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.10a4...V0.0.10a5)

## [V0.0.10a4](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.10a4) (2023-01-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.10a3...V0.0.10a4)

## [V0.0.10a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.10a3) (2023-01-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.10a2...V0.0.10a3)

## [V0.0.10a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.10a2) (2023-01-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.10a1...V0.0.10a2)

## [V0.0.10a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.10a1) (2022-12-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.9...V0.0.10a1)

## [V0.0.9](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.9) (2022-10-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.9a1...V0.0.9)

## [V0.0.9a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.9a1) (2022-10-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.8...V0.0.9a1)

## [V0.0.8](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.8) (2022-10-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.8a6...V0.0.8)

## [V0.0.8a6](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.8a6) (2022-10-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.8a5...V0.0.8a6)

## [V0.0.8a5](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.8a5) (2022-10-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.8a4...V0.0.8a5)

## [V0.0.8a4](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.8a4) (2022-10-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.8a3...V0.0.8a4)

## [V0.0.8a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.8a3) (2022-10-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.8a2...V0.0.8a3)

## [V0.0.8a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.8a2) (2022-10-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.8a1...V0.0.8a2)

## [V0.0.8a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.8a1) (2022-09-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.7...V0.0.8a1)

## [V0.0.7](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.7) (2022-07-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.7a12...V0.0.7)

## [V0.0.7a12](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.7a12) (2022-07-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.7a11...V0.0.7a12)

## [V0.0.7a11](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.7a11) (2022-07-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.7a10...V0.0.7a11)

## [V0.0.7a10](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.7a10) (2022-07-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.7a9...V0.0.7a10)

## [V0.0.7a9](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.7a9) (2022-06-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.7a8...V0.0.7a9)

## [V0.0.7a8](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.7a8) (2022-06-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.7a7...V0.0.7a8)

## [V0.0.7a7](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.7a7) (2022-05-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.7a6...V0.0.7a7)

## [V0.0.7a6](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.7a6) (2022-05-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.7a5...V0.0.7a6)

## [V0.0.7a5](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.7a5) (2022-05-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.7a4...V0.0.7a5)

## [V0.0.7a4](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.7a4) (2022-05-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.7a3...V0.0.7a4)

## [V0.0.7a3](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.7a3) (2022-05-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.7a2...V0.0.7a3)

## [V0.0.7a2](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.7a2) (2022-05-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.7a1...V0.0.7a2)

## [V0.0.7a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.7a1) (2022-05-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.6...V0.0.7a1)

## [V0.0.6](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.6) (2022-03-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.6a1...V0.0.6)

## [V0.0.6a1](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.6a1) (2022-03-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.5...V0.0.6a1)

## [V0.0.5](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.5) (2022-02-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/V0.0.5a12...V0.0.5)

## [V0.0.5a12](https://github.com/OpenVoiceOS/ovos-workshop/tree/V0.0.5a12) (2022-02-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-workshop/compare/d9261b124f73a3e4d50c6edfcd9c2243b2bc3cf6...V0.0.5a12)



\* *This Changelog was automatically generated by [github_changelog_generator](https://github.com/github-changelog-generator/github-changelog-generator)*
