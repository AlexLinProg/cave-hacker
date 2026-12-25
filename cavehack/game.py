import base64
import sys

from .task import Task

INTRO = """
Ты очнулся в темной пещере. На стене мигает старый терминал,
рядом нацарапано: "дальше пройдет только тот, кто прочтет стены".
"""


def ask(prompt):
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return "выход"


def demo_task():
    word = "факел"
    code = base64.b64encode(word.encode()).decode()
    return Task(
        id="demo",
        title="Надпись на стене",
        text=f"На стене выбито: {code}\nЧто тут написано?",
        answer=word,
        hints=[
            "Знак = в конце часто бывает у base64",
            "Попробуй: python -c \"import base64; print(base64.b64decode('...').decode())\"",
        ],
    )


def play_task(task):
    print(f"\n== {task.title} ==")
    print(task.text)
    print("(подсказка - если застрял, выход - в меню)")
    hints_used = 0
    while True:
        guess = ask("ответ> ")
        if guess == "выход":
            return False
        if guess in ("подсказка", "?"):
            if hints_used < len(task.hints):
                print("Подсказка:", task.hints[hints_used])
                hints_used += 1
            else:
                print("Подсказок больше нет, дальше сам)")
            continue
        if task.is_correct(guess):
            print("Верно! Стена дрогнула и отъехала в сторону")
            return True
        print("Не то. Попробуй еще")


def main():
    print(INTRO)
    while True:
        print("1. Начать")
        print("0. Выход")
        choice = ask("> ")
        if choice in ("0", "выход", "q"):
            print("Факел погас. До встречи)")
            return
        if choice == "1":
            play_task(demo_task())
        else:
            print("Не понял, выбери пункт из меню")


if __name__ == "__main__":
    sys.exit(main())
