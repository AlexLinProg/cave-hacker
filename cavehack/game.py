import random
import sys

from .halls import all_halls

INTRO = """
Ты очнулся в темной пещере. На стене мигает старый терминал,
рядом нацарапано: "дальше пройдет только тот, кто прочтет стены".
"""

HINT_COST = 3
MIN_POINTS = 2

SOLVED, SKIPPED, QUIT = "solved", "skipped", "quit"


def ask(prompt):
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return "выход"


def play_task(task, state):
    print(f"\n== {task.title} ==")
    print(task.text)
    print("(подсказка, пропустить, выход)")
    hints_used = 0
    while True:
        guess = ask("ответ> ")
        if not guess:
            continue
        if guess in ("выход", "q"):
            return QUIT
        if guess in ("пропустить", "skip"):
            print(f"Ладно, правильный ответ был: {task.answer}")
            return SKIPPED
        if guess in ("подсказка", "?"):
            if hints_used < len(task.hints):
                print("Подсказка:", task.hints[hints_used])
                hints_used += 1
            else:
                print("Подсказок больше нет, дальше сам)")
            continue
        if task.is_correct(guess):
            points = max(task.points - hints_used * HINT_COST, MIN_POINTS)
            state["score"] += points
            print(f"Верно! +{points} очков. Стена дрогнула и отъехала в сторону")
            return SOLVED
        print("Не то. Попробуй еще")


def play_hall(hall, state):
    print(f"\n### {hall.name} ###")
    print(hall.intro)
    for task in hall.tasks(state["seed"]):
        if play_task(task, state) == QUIT:
            return False
    print(f"\n{hall.name} пройден. Очков: {state['score']}")
    return True


def main():
    state = {"seed": random.randrange(10**6), "score": 0}
    print(INTRO)
    while True:
        print("1. Начать")
        print("0. Выход")
        choice = ask("> ")
        if choice in ("0", "выход", "q"):
            print(f"Факел погас. Очков: {state['score']}. До встречи)")
            return
        if choice == "1":
            for hall in all_halls():
                if not play_hall(hall, state):
                    break
        else:
            print("Не понял, выбери пункт из меню")


if __name__ == "__main__":
    sys.exit(main())
