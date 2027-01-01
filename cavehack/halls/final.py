import base64

from ..crypto import caesar
from ..task import Task
from ..words import RU
from . import Hall


def chain(rng):
    word = rng.choice(RU)
    shift = rng.randint(3, 15)
    inner = f"сдвиг {shift}: {caesar(word, shift)}"
    code = base64.b64encode(inner.encode().hex().encode()).decode()
    return Task(
        id="final_chain",
        title="Последняя дверь",
        text=(
            "На последней двери нет замка, только надпись в несколько слоев:\n"
            f"{code}\n"
            "Сними все слои и скажи слово."
        ),
        answer=word,
        hints=[
            "Сверху base64, но под ним снова не текст",
            "После base64 получится hex, раскодируй и его",
            "Внутри шифр Цезаря, сдвиг написан прямо там",
        ],
        points=30,
    )


HALL = Hall(
    id="final",
    name="Сердце пещеры",
    intro="Ты прошел все залы. Впереди свет, осталась одна дверь.",
    makers=[chain],
)
