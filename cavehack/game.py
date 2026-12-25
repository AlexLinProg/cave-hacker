import sys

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
            print("Залов пока нет, скоро будут")
        else:
            print("Не понял, выбери пункт из меню")


if __name__ == "__main__":
    sys.exit(main())
