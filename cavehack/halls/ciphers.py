from ..crypto import caesar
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


HALL = Hall(
    id="ciphers",
    name="Зал шифров",
    intro="Здесь уже не просто запись байтов. Без ключа текст не прочитать, но ключи тут слабые.",
    makers=[caesar_known, caesar_brute],
)
