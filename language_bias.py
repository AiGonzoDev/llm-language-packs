"""Static C/D profiles for Qwen byte BPE. No server or model changes."""
from pathlib import Path
import unicodedata

import regex

SCRIPTS = {
    "ru": ("Cyrillic",), "ar": ("Arabic",), "el": ("Greek",),
    "he": ("Hebrew",), "hi": ("Devanagari",), "th": ("Thai",),
    "ko": ("Hangul",), "ja": ("Han", "Hiragana", "Katakana"),
    "zh": ("Han",), "fr": ("Latin",), "en": ("Latin",),
}
DATA = Path(__file__).with_name("bias_data")
LETTERS = regex.compile(r"[\p{L}\p{M}]+")
NAMES = sorted({name for names in SCRIPTS.values() for name in names})
PATTERNS = {s: regex.compile(rf"(?V1)[\p{{scx={s}}}]+") for s in NAMES}
KNOWN = regex.compile("|".join(rf"\p{{sc={s}}}" for s in NAMES))
FRENCH = regex.compile("[a-zàâæçéèêëîïôœùûüÿ]+")


def french_piece(text):
    text = unicodedata.normalize("NFC", text.strip()).lower().lstrip("'’-")
    return text in {"\u0300", "\u0301", "\u0302", "\u0308", "\u0327"} or (
        not text.isascii() and bool(FRENCH.fullmatch(text))
    )


def technical_ids(tokenizer, words):
    terms = set((DATA / "technical.words").read_text(encoding="ascii").split())
    protected = {i for i, word in words.items() if word.lower() in terms}
    for term in terms:
        for form in (term, term.title(), term.upper()):
            for prefix in ("", " ", "_", "."):
                for i in tokenizer.encode(prefix + form):
                    if len(words.get(i, "")) >= 3:
                        protected.add(i)
    return protected


class BiasIndex:
    """Classify once per tokenizer, including IDs outside the draft shortlist."""

    def __init__(self, tokenizer, coding=False):
        self.groups = {}
        self.french = set()
        self.english_only = set()
        english = set((DATA / "english.words").read_text(encoding="ascii").split())
        words = {}
        special = set(tokenizer.special_ids.values())
        if len(tokenizer.token_types) != len(tokenizer.tokens):
            raise ValueError("token type count does not match vocabulary")
        for i, kind in enumerate(tokenizer.token_types):
            if kind != 1 or i in special:
                continue
            raw = tokenizer.decode([i])
            word = raw.strip()
            if french_piece(raw):
                self.french.add(i)
            if not LETTERS.fullmatch(word) or not any(c.isalpha() for c in word):
                continue
            if word.isascii():
                words[i] = word
                if raw == " " + word and word in english:
                    self.english_only.add(i)
                continue
            scripts = tuple(s for s, pattern in PATTERNS.items() if pattern.fullmatch(word))
            if not scripts and KNOWN.search(word):
                continue  # mixed scripts
            self.groups.setdefault(scripts, []).append(i)
        self.ascii_ids = set(words)
        self.protected = technical_ids(tokenizer, words) if coding else None

    def weights(self, lang, profile):
        keep = set(SCRIPTS[lang])
        if lang == "ko":
            keep.add("Han")
        result = {}
        for scripts, ids in self.groups.items():
            if keep.isdisjoint(scripts):
                result.update(dict.fromkeys(ids, -3.0 if "Han" in scripts else -0.45))
        # Reproduce the English stress test as well as the French Hunspell filter.
        english = self.english_only if lang == "fr" else self.ascii_ids
        if profile == "coding" and self.protected is not None:
            result.update(dict.fromkeys(english - self.protected, -0.30))
        elif profile == "general":
            result.update(dict.fromkeys(english, -0.10))
        else:
            raise ValueError("unknown or uninitialized bias profile")
        return result
