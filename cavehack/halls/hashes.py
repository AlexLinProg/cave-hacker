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


HALL = Hall(
    id="hashes",
    name="Зал отпечатков",
    intro=(
        "Тут каждое слово превратили в отпечаток - хеш. Обратно его не развернуть,\n"
        "но если знать, что искать, можно сравнить."
    ),
    makers=[identify],
)
