import random
import string


def generate_email():
    random_number = random.randint(100, 999)

    return f"Ekaterina_Ialovega_50_{random_number}@yandex.ru"


def generate_password():
    return ''.join(
        random.choices(
            string.ascii_letters + string.digits,
            k=8
        )
    )