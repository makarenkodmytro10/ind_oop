# Клас столика (Table)
from order import Order


class Table:
    """
    Клас, який представляє столик у ресторані
    Використовує агрегацію з Order
    """

    def __init__(self, table_number: int, capacity: int):
        """
        Ініціалізація столика
        :param table_number: Номер столика
        :param capacity: Кількість місць
        """
        self.table_number = table_number
        self.capacity = capacity
        self.current_order = None  # Агрегація: столик може мати замовлення
        self.is_occupied = False

    def assign_order(self, order: Order):
        """
        Призначити замовлення столику
        :param order: Замовлення (Order)
        """
        self.current_order = order
        self.is_occupied = True
        print(f"[Столик {self.table_number}] Призначено замовлення #{order.order_id}")

    def get_order(self):
        """Отримати замовлення столику"""
        return self.current_order

    def clear_table(self):
        """Очистити столик після гостей"""
        print(f"[Столик {self.table_number}] Столик очищений та готовий для нових гостей")
        self.current_order = None
        self.is_occupied = False

    def display_table_status(self):
        """Вивести статус столика"""
        status = "Зайнято" if self.is_occupied else "Вільно"
        print(f"\nСтолик #{self.table_number}:")
        print(f"  Місць: {self.capacity}")
        print(f"  Статус: {status}")
        if self.current_order:
            print(f"  Замовлення: #{self.current_order.order_id} ({self.current_order.status})")
