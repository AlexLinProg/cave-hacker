from ..crypto import caesar, vigenere, xor_bytes
from ..task import Task
from ..words import EN, RU
from . import Hall


def caesar_known(rng):
    word = rng.choice(RU)
    shift = rng.randint(3, 10)
    return Task(
        id="ciph_caesar",
        title="Сдвинутые буквы",
        text=(
            f"На двери: {caesar(word, shift)}\n"
            f"Внизу приписка: \"каждую букву сдвинул на {shift} вперед\". Что было написано?"
        ),
        answer=word,
        hints=[
            "Это шифр Цезаря. Чтобы расшифровать, сдвигай каждую букву назад",
            "Алфавит по кругу: после я снова идет а. Буквы ё тут нет",
        ],
    )


def caesar_brute(rng):
    phrase = f"the {rng.choice(EN)} is behind the {rng.choice(EN)}"
    shift = rng.randint(1, 25)
    return Task(
        id="ciph_brute",
        title="Записка без ключа",
        text=f"Записка, ключа нет:\n{caesar(phrase, shift)}\nРасшифруй всю фразу.",
        answer=phrase,
        hints=[
            "Снова Цезарь, но сдвиг неизвестен. Вариантов всего 25, можно перебрать все",
            "Короткое слово из трех букв в начале часто оказывается the",
        ],
        points=15,
    )


def vigenere_key(rng):
    key = rng.choice(["ugh", "grr", "bonk", "ooga"])
    phrase = f"bring the {rng.choice(EN)} to the {rng.choice(EN)}"
    return Task(
        id="ciph_vigenere",
        title="Шифр вождя",
        text=(
            f"Вождь пишет хитрее:\n{vigenere(phrase, key)}\n"
            f"Ключ он кричит каждое утро: \"{key.upper()}!\" Расшифруй фразу."
        ),
        answer=phrase,
        hints=[
            "Это шифр Виженера: каждая буква сдвигается на свою букву ключа (a=0, b=1 ...)",
            "Ключ повторяется по кругу и идет только по буквам, пробелы пропускаются",
            "Первая буква сдвинута назад на первую букву ключа, вторая на вторую и так далее",
        ],
        points=15,
    )


def xor_single(rng):
    word = rng.choice(EN)
    message = f"cave:{word}"
    key = rng.randint(1, 255)
    code = xor_bytes(message.encode(), bytes([key])).hex()
    return Task(
        id="ciph_xor",
        title="Светящиеся камни",
        text=(
            f"Камни мигают байтами:\n{code}\n"
            "Их поксорили одним байтом. Известно, что сообщение начинается с cave:\n"
            "Какое слово идет после двоеточия?"
        ),
        answer=word,
        hints=[
            "XOR обратим: (a ^ k) ^ k = a. И еще a ^ (a ^ k) = k",
            "Первый байт шифра xor 'c' (0x63) и есть ключ",
            "bytes(b ^ key for b in bytes.fromhex('...'))",
        ],
        points=20,
    )


HALL = Hall(
    id="ciphers",
    name="Зал шифров",
    intro="Здесь уже не просто запись байтов. Без ключа текст не прочитать, но ключи тут слабые.",
    makers=[caesar_known, caesar_brute, vigenere_key, xor_single],
)
