import string

RU_LOWER = "абвгдежзийклмнопрстуфхцчшщъыьэюя"
EN_LOWER = string.ascii_lowercase


def _shift_char(ch, shift):
    for alphabet in (EN_LOWER, RU_LOWER):
        lower = ch.lower()
        if lower in alphabet:
            new = alphabet[(alphabet.index(lower) + shift) % len(alphabet)]
            return new.upper() if ch.isupper() else new
    return ch


def caesar(text, shift):
    return "".join(_shift_char(ch, shift) for ch in text)
