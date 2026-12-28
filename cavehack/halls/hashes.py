import hashlib

from ..task import Task
from ..words import EN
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


HALL = Hall(
    id="hashes",
    name="Зал отпечатков",
    intro=(
        "Тут каждое слово превратили в отпечаток - хеш. Обратно его не развернуть,\n"
        "но если знать, что искать, можно сравнить."
    ),
    makers=[identify, crack],
)
