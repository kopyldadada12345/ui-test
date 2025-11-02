import random
import string


def generate_post_code() -> str:
    return "".join(random.choices(string.digits, k=10))


def generate_first_name_from_post_code(post_code: str) -> str:
    if len(post_code) != 10 or not post_code.isdigit():
        raise ValueError("Post code должен состоять из 10 цифр.")
    letters = []
    for idx in range(0, len(post_code), 2):
        chunk = post_code[idx: idx + 2]
        value = int(chunk) % 26
        letters.append(chr(value + 97))  # 97 = ord('a')
    return "".join(letters)


def generate_last_name(length: int = 6) -> str:
    length = max(length, 3)
    return "".join(random.choices(string.ascii_letters, k=length)).capitalize()