import json
import random
from pathlib import Path

SAVE_PATH = Path.home() / ".cave-hacker" / "save.json"


def new_state():
    return {"seed": random.randrange(10**6), "score": 0, "done": {}}


def load(path=SAVE_PATH):
    if not path.exists():
        return new_state()
    return json.loads(path.read_text(encoding="utf-8"))


def save(state, path=SAVE_PATH):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
