"""Latin display names for Ukrainian source names outside the Ukrainian UI."""

from __future__ import annotations

import re

# Official Ukrainian romanization (Cabinet of Ministers resolution No. 55, 2010).
_LETTERS = {
    "а": "a", "б": "b", "в": "v", "г": "h", "ґ": "g", "д": "d", "е": "e",
    "є": "ie", "ж": "zh", "з": "z", "и": "y", "і": "i", "ї": "i", "й": "i",
    "к": "k", "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r",
    "с": "s", "т": "t", "у": "u", "ф": "f", "х": "kh", "ц": "ts", "ч": "ch",
    "ш": "sh", "щ": "shch", "ь": "", "ю": "iu", "я": "ia", "'": "", "’": "",
    "ʼ": "",
}  # fmt: skip
_WORD_INITIAL = {"є": "ye", "ї": "yi", "й": "y", "ю": "yu", "я": "ya"}
_WORD = re.compile(r"[А-ЩЬЮЯЄІЇҐа-щьюяєіїґ'’ʼ]+")


def _word(word: str) -> str:
    lower = word.lower()
    all_caps = len(word) > 1 and word.isupper()
    parts = []
    for index, letter in enumerate(lower):
        if index == 0 and letter in _WORD_INITIAL:
            latin = _WORD_INITIAL[letter]
        elif letter == "г" and index and lower[index - 1] == "з":
            latin = "gh"  # зг is romanized as zgh, not zh.
        else:
            latin = _LETTERS.get(letter, letter)
        if word[index].isupper():
            latin = latin.upper() if all_caps else latin.capitalize()
        parts.append(latin)
    return "".join(parts)


def transliterate(text: str) -> str:
    """Romanize the Cyrillic words in a Ukrainian name, keeping everything else."""
    return _WORD.sub(lambda match: _word(match.group()), text)


def display_name(name: str, language: str) -> str:
    """Return the source name for Ukrainian, a romanized one for other languages."""
    return name if language == "uk" else transliterate(name)
