import re
from models.exceptions import ValidationError

class User:
    def __init__(self, name, email):
        self._email = None
        self.set_email(email)  # валидация сразу при создании
        self.name = name

    def get_email(self):
        return self._email

    def set_email(self, email):
        pattern = r"[^@\s]+@[^@\s]+\.[^@\s]+"
        if not re.match(pattern, email):
            raise ValidationError("Неверный формат email")
        self._email = email

    def get_info(self):
        return f"Пользователь: {self.name}, Email: {self._email}"
