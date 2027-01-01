import random
from dataclasses import dataclass


@dataclass
class Hall:
    id: str
    name: str
    intro: str
    makers: list

    def tasks(self, seed):
        result = []
        for make in self.makers:
            # у каждого задания свой генератор, чтобы порядок не влиял на данные
            rng = random.Random(f"{seed}:{self.id}:{make.__name__}")
            result.append(make(rng))
        return result


def all_halls():
    from . import ciphers, encodings, final, hashes, logs

    return [encodings.HALL, hashes.HALL, ciphers.HALL, logs.HALL, final.HALL]
