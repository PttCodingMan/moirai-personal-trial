import re


def slugify(text):
    return "-".join(re.findall(r"[a-z0-9]+", text.lower()))


def word_count(text):
    return len(text.split())


ELLIPSIS = "…"


def truncate(text, n):
    if len(text) <= n:
        return text
    if n <= 0:
        return ""
    return text[: n - 1] + ELLIPSIS


def shout(text):
    return text.upper().rstrip("!") + "!"


def whisper(text):
    return text.lower() + "..."


def mumble(text):
    return text.lower().replace(" ", "")


def title_case(text):
    return " ".join(word.capitalize() for word in text.split())


def reverse_words(text):
    return " ".join(reversed(text.split()))


def snake_case(text):
    return "_".join(re.findall(r"[a-z0-9]+", text.lower()))
