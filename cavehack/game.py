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
    )


def play_task(task):
    print(f"\n== {task.title} ==")
    print(task.text)
    while True:
        guess = ask("ответ> ")
        if guess == "выход":
            return False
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
