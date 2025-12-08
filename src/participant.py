# Абстрактний клас учасника обслуговування
from abc import ABC, abstractmethod


class Participant(ABC):
    """
    Абстрактний клас для всіх учасників обслуговування в ресторані
    """

    def __init__(self, name: str):
        """
        Ініціалізація учасника з ім'ям
        :param name: Ім'я учасника
        """
        self.name = name

    @abstractmethod
    def perform_action(self):
        """Абстрактний метод для виконання дії"""
        pass

    def introduce(self):
        """Фінальний метод для представлення"""
        return f"Я {self.name}, я тут, щоб допомогти!"
