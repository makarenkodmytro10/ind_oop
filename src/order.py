# Клас замовлення (Order)
from order_item import OrderItem


class Order:
    """
    Клас, який представляє замовлення ресторану
    Використовує композицію з OrderItem
    """

    def __init__(self, order_id: int):
        """
        Ініціалізація замовлення
        :param order_id: Унікальний ID замовлення
        """
        self.order_id = order_id
        self.items = []  # Композиція: замовлення містить позиції
        self.status = "новоутворене"

    def add_item(self, item: OrderItem):
        """
        Додати позицію до замовлення
        :param item: Позиція замовлення (OrderItem)
        """
        self.items.append(item)
        print(f"[Замовлення {self.order_id}] Додана позиція: {item}")

    def change_status(self, new_status: str):
        """
        Змінити статус замовлення
        :param new_status: Новий статус
        """
        self.status = new_status
        print(f"[Замовлення {self.order_id}] Статус змінено на: {new_status}")

    def get_total_price(self) -> float:
        """Отримати загальну вартість замовлення"""
        return sum(item.get_total_price() for item in self.items)

    def get_status(self):
        """Отримати поточний статус замовлення"""
        return self.status

    def display_order(self):
        """Вивести деталі замовлення"""
        print(f"\n=== Замовлення #{self.order_id} ===")
        print(f"Статус: {self.status}")
        if self.items:
            for item in self.items:
                print(f"  - {item}")
            print(f"Загальна вартість: {self.get_total_price():.2f} грн")
        else:
            print("  Замовлення пусте")
