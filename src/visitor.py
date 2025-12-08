# Клас Відвідувача (Visitor)
from participant import Participant
from reservation import Reservation


class Visitor(Participant, Reservation):
    """
    Клас, який представляє відвідувача ресторану
    Реалізує інтерфейс Reservation та успадковує Participant
    """

    def __init__(self, name: str, table_number: int):
        """
        Ініціалізація відвідувача
        :param name: Ім'я відвідувача
        :param table_number: Номер столика
        """
        super().__init__(name)
        self.table_number = table_number
        self.order = None

    def scan_menu(self):
        """Сканувати меню"""
        print(f"[{self.name}] Сканую QR-код меню на столику {self.table_number}...")

    def make_order(self):
        """Зробити замовлення"""
        self.scan_menu()
        print(f"[{self.name}] Робию замовлення...")
        return True

    def confirm_order(self):
        """Підтвердити замовлення (зазвичай робить офіціант)"""
        print(f"[{self.name}] Замовлення відправлено на кухню")

    def mark_ready(self):
        """Позначити готовність (не використовується для Visitor)"""
        pass

    def pay(self):
        """Оплатити замовлення безконтактно"""
        print(f"[{self.name}] Виконую безконтактну оплату за столиком {self.table_number}...")
        print(f"[{self.name}] Оплата прийнята успішно!")

    def rate_service(self, rating: int):
        """
        Оцінити сервіс
        :param rating: Оцінка від 1 до 5
        """
        print(f"[{self.name}] Оцінюю сервіс: {rating}/5 зірок")

    def perform_action(self):
        """Виконати основну дію відвідувача"""
        print(f"\n{self.introduce()}")
        self.make_order()
        self.confirm_order()
        self.pay()
        self.rate_service(5)
