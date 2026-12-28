from dataclasses import dataclass, field


def normalize(text):
    return " ".join(text.strip().lower().split())


@dataclass
class Task:
    id: str
    title: str
    text: str
    answer: str
    hints: list = field(default_factory=list)
    points: int = 10
    # другие варианты ответа, которые тоже засчитываем
    also: list = field(default_factory=list)

    def is_correct(self, guess):
        guess = normalize(guess)
        return any(guess == normalize(a) for a in [self.answer, *self.also])
