import re


def check_password_strength(password):

    if len(password) < 6:
        return "Weak"

    if (
        re.search(r"[A-Z]", password)
        and re.search(r"\d", password)
        and re.search(r"[!@#$%^&*]", password)
    ):
        return "Strong"

    return "Medium"
