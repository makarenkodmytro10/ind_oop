# Клас Офіціанта (Waiter)
from participant import Participant
from reservation import Reservation


class Waiter(Participant, Reservation):
    """
    Клас, який представляє офіціанта ресторану
    Реалізує інтерфейс Reservation та успадковує Participant
    """

    def __init__(self, name: str, employee_id: int):
        """
        Ініціалізація офіціанта
        :param name: Ім'я офіціанта
        :param employee_id: ID працівника
        """
        super().__init__(name)
        self.employee_id = employee_id

    def make_order(self):
        """Зробити замовлення (приймає від відвідувача)"""
        print(f"[Офіціант {self.name}] Приймаю замовлення від відвідувача...")

    def confirm_order(self):
        """Підтвердити замовлення"""
        print(f"[Офіціант {self.name}] Підтверджую замовлення і перевіряю алергени...")

    def mark_ready(self):
        """Позначити готовність (не використовується для Waiter)"""
        pass

    def check_allergens(self):
        """Перевірити наявність алергенів у замовленні"""
        print(f"[Офіціант {self.name}] Перевіряю інформацію про алергени для всіх позицій")

    def serve_order(self, order):
        """
        Подати замовлення
        :param order: Замовлення, яке подається
        """
        print(f"[Офіціант {self.name}] Подаю готове замовлення клієнту")

    def perform_action(self):
        """Виконати основну дію офіціанта"""
        print(f"\n{self.introduce()}")
        self.make_order()
        self.confirm_order()
        self.check_allergens()
        self.serve_order(None)
