# Клас позиції замовлення (OrderItem)


class OrderItem:
    """
    Клас, який представляє позицію в замовленні
    """

    def __init__(self, dish_name: str, quantity: int, price: float):
        """
        Ініціалізація позиції замовлення
        :param dish_name: Назва страви
        :param quantity: Кількість порцій
        :param price: Ціна за одиницю
        """
        self.dish_name = dish_name
        self.quantity = quantity
        self.price = price

    def get_total_price(self) -> float:
        """Отримати загальну вартість позиції"""
        return self.quantity * self.price

    def __str__(self):
        """Рядкове представлення позиції"""
        return f"{self.dish_name} x{self.quantity} = {self.get_total_price():.2f} грн"
