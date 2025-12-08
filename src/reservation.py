# Інтерфейс для резервування та замовлення
from abc import ABC, abstractmethod


class Reservation(ABC):
    """
    Інтерфейс для операцій резервування і замовлення
    """

    @abstractmethod
    def make_order(self):
        """Зробити замовлення"""
        pass

    @abstractmethod
    def confirm_order(self):
        """Підтвердити замовлення"""
        pass

    @abstractmethod
    def mark_ready(self):
        """Позначити готовність страв"""
        pass
