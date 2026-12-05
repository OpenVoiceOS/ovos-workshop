# Copyright 2026 OpenVoiceOS
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""
Utility functions for skills, including word list joining with language-specific euphony
and error traceback formatting.
"""

from typing import Dict, List, Optional

from ovos_utils.log import LOG
from ovos_workshop.resource_files import CoreResources


def simple_trace(stack_trace: List[str]) -> str:
    """
    "Traceback:\n" followed by the non-empty lines of `stack_trace`, without
    its last line. Each line ends with a newline.
    """
    return 'Traceback:\n' + ''.join(line for line in stack_trace[:-1]
                                    if line.strip())


def _get_word(lang: str, connector: str) -> str:
    """Get connector word translation for a language.

    Args:
        lang: BCP-47 language code
        connector: Connector key ("and" or "or")

    Returns:
        Translated connector word, or ", " as fallback
    """
    data = CoreResources(lang).load_json_file("word_connectors")
    if connector in data:
        return data[connector]
    LOG.warning(f"untranslated word connector '{connector}' for lang: {lang}")
    return ", "


def _load_euphony_rules(lang: str) -> Optional[Dict]:
    """Load euphony.json for a language if it exists.

    Args:
        lang: BCP-47 language tag

    Returns:
        Dict with euphony rules or None if not found
    """
    try:
        return CoreResources(lang).load_json_file("euphony")
    except Exception:
        return None


def _normalize_word(word: str, rules: dict) -> str:
    """Apply the `normalize` section of the euphony rules to a word."""
    if not word:
        return word

    normalize = rules.get("normalize", {})
    if normalize.get("strip_leading_h"):
        word = word.lstrip("h")
    for old, new in normalize.get("replace_accents", {}).items():
        word = word.replace(old, new)
    return word


def _apply_euphony(connector: str, next_word: str, rules: dict) -> str:
    """
    The connector that the first matching euphony rule gives for the word
    that follows, else `connector`.

    Each entry of `rules["rules"]` may have:
        - "connector": connector string the rule applies to
        - "condition": one of "starts_with_vowel", "starts_with_letter", "starts_with_any_except"
        - "replace_with": replacement connector to use when the rule matches
        - "vowels"/"letters": lists of characters used for matching
        - "excluded_patterns": list of prefixes to exclude for "starts_with_any_except"
    """
    if not next_word or not rules:
        return connector

    for rule in rules.get("rules", []):
        if rule.get("connector") != connector:
            continue

        condition = rule.get("condition")
        normalized_next = _normalize_word(next_word.lower(), rules)
        first_char = normalized_next[0] if normalized_next else ""

        if condition == "starts_with_vowel":
            vowels = rule.get("vowels", [])
            if first_char in vowels:
                return rule.get("replace_with", connector)

        elif condition == "starts_with_letter":
            letters = rule.get("letters", [])
            if first_char in letters:
                return rule.get("replace_with", connector)

        elif condition == "starts_with_any_except":
            excluded = rule.get("excluded_patterns", [])
            if not any(normalized_next.startswith(p) for p in excluded):
                letters = rule.get("letters", [])
                if first_char in letters:
                    return rule.get("replace_with", connector)

    return connector


def join_word_list(items: List[str], connector: str, sep: str, lang: str) -> str:
    """Join a list into a phrase with the connector word and the euphony
    rules (euphony.json) of the language.

    Examples:
        join_word_list(["a", "b", "c"], "and", ",", "en-US")
        -> "a, b and c"

        join_word_list(["inverno", "estate"], "and", ",", "it-IT")
        -> "inverno ed estate"  (euphony: e + vowel e -> ed)

        join_word_list(["Juan", "Irene"], "and", ",", "es-ES")
        -> "Juan e Irene"  (euphony: y + i -> e)

    Args:
        items: List of items to join
        connector: Connector word key ("and" or "or")
        sep: Separator between items, "," when empty
        lang: BCP-47 language tag
    """
    if not items:
        return ""
    if len(items) == 1:
        return str(items[0])

    connector_word = _get_word(lang, connector)
    euphony_rules = _load_euphony_rules(lang)
    if euphony_rules:
        connector_word = _apply_euphony(connector_word, str(items[-1]), euphony_rules)

    if len(items) == 2:
        return f"{items[0]} {connector_word} {items[1]}"
    sep = sep + " " if sep else ", "
    return (sep.join(str(item) for item in items[:-1]) +
            " " + connector_word +
            " " + items[-1])
