# Сервіс оплати (PaymentService)


class PaymentService:
    """
    Клас для обробки платежів у ресторані
    Має залежність від Order
    """

    def __init__(self, payment_method: str = "безконтактна"):
        """
        Ініціалізація сервісу оплати
        :param payment_method: Спосіб оплати
        """
        self.payment_method = payment_method
        self.transactions = []  # Список всіх транзакцій

    def process_payment(self, order):
        """
        Обробити платіж за замовлення
        :param order: Замовлення для оплати (залежність)
        """
        total_amount = order.get_total_price()
        print(f"\n[Сервіс оплати] Обробляю платіж...")
        print(f"[Сервіс оплати] Сума: {total_amount:.2f} грн")
        print(f"[Сервіс оплати] Спосіб оплати: {self.payment_method}")
        
        transaction = {
            "order_id": order.order_id,
            "amount": total_amount,
            "status": "завершено",
            "method": self.payment_method
        }
        self.transactions.append(transaction)
        print(f"[Сервіс оплати] Платіж успішно завершено!")

    def confirm_payment(self, order):
        """
        Підтвердити платіж
        :param order: Замовлення для підтвердження
        """
        print(f"[Сервіс оплати] Підтверджую оплату за замовленням #{order.order_id}")

    def get_transaction_history(self):
        """Отримати історію транзакцій"""
        return self.transactions
