from ..crypto import caesar
from ..task import Task
from ..words import RU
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


HALL = Hall(
    id="ciphers",
    name="Зал шифров",
    intro="Здесь уже не просто запись байтов. Без ключа текст не прочитать, но ключи тут слабые.",
    makers=[caesar_known],
)
