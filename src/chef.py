# Клас Шефа-кухаря (Chef)
from participant import Participant
from reservation import Reservation


class Chef(Participant, Reservation):
    """
    Клас, який представляє шефа-кухаря
    Реалізує інтерфейс Reservation та успадковує Participant
    """

    def __init__(self, name: str, specialization: str):
        """
        Ініціалізація шефа-кухаря
        :param name: Ім'я шефа
        :param specialization: Спеціалізація (напр. "італійська кухня")
        """
        super().__init__(name)
        self.specialization = specialization

    def make_order(self):
        """Зробити замовлення (не використовується для Chef)"""
        pass

    def confirm_order(self):
        """Підтвердити замовлення (не використовується для Chef)"""
        pass

    def mark_ready(self):
        """Позначити готовність страв"""
        print(f"[Шеф {self.name}] Позначаю страви як готові на кухонному екрані")

    def prepare_dish(self, dish_name: str):
        """
        Готувати страву
        :param dish_name: Назва страви
        """
        print(f"[Шеф {self.name}] Готую {dish_name}...")

    def get_specialization(self):
        """Отримати спеціалізацію шефа"""
        return f"Спеціалізація: {self.specialization}"

    def perform_action(self):
        """Виконати основну дію шефа"""
        print(f"\n{self.introduce()}")
        print(f"[Шеф {self.name}] {self.get_specialization()}")
        self.prepare_dish("Паста Карбонара")
        self.prepare_dish("Салат Цезар")
        self.mark_ready()
