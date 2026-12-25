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

    def is_correct(self, guess):
        return normalize(guess) == normalize(self.answer)
