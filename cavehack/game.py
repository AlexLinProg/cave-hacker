import random
import sys

from .halls import all_halls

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


def play_hall(hall, seed):
    print(f"\n### {hall.name} ###")
    print(hall.intro)
    for task in hall.tasks(seed):
        if not play_task(task):
            return


def main():
    seed = random.randrange(10**6)
    print(INTRO)
    while True:
        print("1. Начать")
        print("0. Выход")
        choice = ask("> ")
        if choice in ("0", "выход", "q"):
            print("Факел погас. До встречи)")
            return
        if choice == "1":
            for hall in all_halls():
                play_hall(hall, seed)
        else:
            print("Не понял, выбери пункт из меню")


if __name__ == "__main__":
    sys.exit(main())
