import hashlib

from ..task import Task
from ..words import EN, RU
from . import Hall

ALGOS = {"md5": ["md-5"], "sha1": ["sha-1"], "sha256": ["sha-256", "sha2", "sha-2"]}


def identify(rng):
    algo = rng.choice(sorted(ALGOS))
    digest = hashlib.new(algo, rng.choice(EN).encode()).hexdigest()
    return Task(
        id="hash_algo",
        title="Отпечаток на камне",
        text=f"На камне выдолблен отпечаток:\n{digest}\nКаким алгоритмом его сделали? (md5, sha1 или sha256)",
        answer=algo,
        also=ALGOS[algo],
        hints=[
            "Посчитай, сколько тут символов",
            "Один hex-символ = 4 бита. Длина хеша у каждого алгоритма своя",
            "md5 - 32 символа, sha1 - 40, sha256 - 64",
        ],
    )


def crack(rng):
    words = rng.sample(EN, 6)
    secret = rng.choice(words)
    digest = hashlib.md5(secret.encode()).hexdigest()
    listing = ", ".join(words)
    return Task(
        id="hash_crack",
        title="Запертая решетка",
        text=(
            f"На решетке замок, а под ним md5 пароля:\n{digest}\n"
            f"На полу валяется обрывок со словами: {listing}\nКакое из них пароль?"
        ),
        answer=secret,
        hints=[
            "Хеш не расшифровать, но можно посчитать хеш каждого слова и сравнить",
            "Так и работает перебор по словарю, только у настоящих словарей миллионы слов",
            "python -c \"import hashlib; print(hashlib.md5(b'слово').hexdigest())\"",
        ],
    )


def integrity(rng):
    scrolls = [f"{rng.choice(RU)} спрятан в {rng.randint(2, 99)} шагах от входа" for _ in range(3)]
    sums = [hashlib.sha256(text.encode()).hexdigest() for text in scrolls]
    bad = rng.randrange(3)
    # кто-то подменил число в одном свитке, а сумму старую оставил
    word, _, rest = scrolls[bad].partition(" спрятан в ")
    steps = int(rest.split()[0])
    scrolls[bad] = f"{word} спрятан в {steps + rng.randint(1, 9)} шагах от входа"
    lines = [f'{i + 1}. "{text}"\n   sha256: {digest}' for i, (text, digest) in enumerate(zip(scrolls, sums))]
    return Task(
        id="hash_integrity",
        title="Три свитка",
        text=(
            "Хранитель записал sha256 каждого свитка, чтобы никто не подделал.\n"
            + "\n".join(lines)
            + "\nКакой свиток подменили? (номер)"
        ),
        answer=str(bad + 1),
        hints=[
            "Посчитай sha256 текста каждого свитка (без кавычек) и сравни с записанным",
            "Достаточно поменять одну цифру, и хеш станет совсем другим",
            "python -c \"import hashlib; print(hashlib.sha256('текст'.encode()).hexdigest())\"",
        ],
    )


HALL = Hall(
    id="hashes",
    name="Зал отпечатков",
    intro=(
        "Тут каждое слово превратили в отпечаток - хеш. Обратно его не развернуть,\n"
        "но если знать, что искать, можно сравнить."
    ),
    makers=[identify, crack, integrity],
)
