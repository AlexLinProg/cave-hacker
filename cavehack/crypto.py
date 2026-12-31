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


def vigenere(text, key, decrypt=False):
    shifts = [EN_LOWER.index(k) for k in key.lower() if k in EN_LOWER]
    if not shifts:
        raise ValueError("в ключе нет латинских букв")
    out = []
    i = 0
    for ch in text:
        if ch.lower() in EN_LOWER:
            shift = shifts[i % len(shifts)]
            out.append(_shift_char(ch, -shift if decrypt else shift))
            i += 1
        else:
            out.append(ch)
    return "".join(out)


def xor_bytes(data, key):
    if not key:
        raise ValueError("пустой ключ")
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))
