import base64
from urllib.parse import quote

from ..task import Task
from ..words import EN, RU
from . import Hall


def b64_word(rng):
    word = rng.choice(RU)
    code = base64.b64encode(word.encode()).decode()
    return Task(
        id="enc_b64",
        title="Надпись на стене",
        text=f"На стене выбито: {code}\nЧто тут написано?",
        answer=word,
        hints=[
            "Знак = в конце часто бывает у base64",
            "Base64 кодирует байты, а русские буквы в UTF-8 занимают по 2 байта",
            "python -c \"import base64; print(base64.b64decode('...').decode())\"",
        ],
    )


def hex_word(rng):
    word = rng.choice(EN)
    code = word.encode().hex()
    return Task(
        id="enc_hex",
        title="Цифры у костра",
        text=f"У потухшего костра кто-то оставил: {code}\nЧто это за слово?",
        answer=word,
        hints=[
            "Только цифры 0-9 и буквы a-f, это шестнадцатеричная запись",
            "Каждые два символа - один байт, а байт тут - одна латинская буква",
            "bytes.fromhex('...').decode()",
        ],
    )


def binary_word(rng):
    word = rng.choice(EN)
    code = " ".join(format(b, "08b") for b in word.encode())
    return Task(
        id="enc_bin",
        title="Зарубки на палке",
        text=f"На палке зарубки, длинные и короткие:\n{code}\nРасшифруй.",
        answer=word,
        hints=[
            "Группы по 8 штук - это байты в двоичном виде",
            "01100001 это 97, а 97 это буква a в ASCII",
            "''.join(chr(int(x, 2)) for x in '...'.split())",
        ],
    )


def url_word(rng):
    word = rng.choice(RU)
    code = "/cave?door=" + quote(word)
    return Task(
        id="enc_url",
        title="Адрес из ракушек",
        text=f"Ракушки сложены в строку:\n{code}\nКакое слово в параметре door?",
        answer=word,
        hints=[
            "Так браузер записывает адреса, в которых есть не латинские символы",
            "%D1%84 - это два байта одной русской буквы в UTF-8",
            "from urllib.parse import unquote",
        ],
    )


HALL = Hall(
    id="encodings",
    name="Зал кодировок",
    intro="Стены исписаны странными знаками. Это не шифр, просто другой способ записать те же байты.",
    makers=[b64_word, hex_word, binary_word, url_word],
)
