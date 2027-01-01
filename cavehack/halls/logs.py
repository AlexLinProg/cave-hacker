from ..task import Task
from . import Hall

# адреса из диапазонов для документации, они ни к кому не ведут
NETS = ["192.0.2.", "198.51.100.", "203.0.113."]
USERS = ["grr", "ukh", "ogg", "shaman", "admin", "root"]


def _ip(rng):
    return rng.choice(NETS) + str(rng.randint(2, 254))


def _ips(rng, count):
    result = set()
    while len(result) < count:
        result.add(_ip(rng))
    return sorted(result)


def _gate_log(rng, events):
    # формат почти как у auth.log в линуксе, только демон свой
    lines = []
    minute, second = rng.randint(0, 50), 0
    for ok, user, ip in events:
        second += rng.randint(1, 20)
        minute += second // 60
        second %= 60
        word = "Accepted" if ok else "Failed"
        lines.append(f"Dec 25 03:{minute % 60:02d}:{second:02d} cave gate[{rng.randint(1000, 9999)}]: "
                     f"{word} password for {user} from {ip}")
    return "\n".join(lines)


def brute_ip(rng):
    ips = _ips(rng, 4)
    rng.shuffle(ips)
    attacker, *others = ips
    events = [(False, rng.choice(USERS), attacker) for _ in range(7)]
    for ip in others:
        events += [(False, rng.choice(USERS), ip) for _ in range(rng.randint(1, 3))]
        events.append((True, rng.choice(USERS), ip))
    rng.shuffle(events)
    return Task(
        id="log_brute",
        title="Следы у входа",
        text=f"Журнал ворот пещеры:\n{_gate_log(rng, events)}\nС какого адреса кто-то ломился в пещеру?",
        answer=attacker,
        hints=[
            "Failed password - неудачная попытка входа. Посчитай их для каждого адреса",
            "Ошибиться пару раз может каждый, а вот много неудач с одного адреса это перебор",
        ],
    )


HALL = Hall(
    id="logs",
    name="Зал журналов",
    intro="Сторожа пещеры записывают каждого, кто подходит к воротам. Пора почитать их записи.",
    makers=[brute_ip],
)
