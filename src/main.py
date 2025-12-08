# Основна програма демонстрації роботи ресторану
from visitor import Visitor
from waiter import Waiter
from chef import Chef
from order import Order
from order_item import OrderItem
from table import Table
from payment_service import PaymentService


def main():
    """
    Основна функція для демонстрації роботи об'єктно-орієнтованої системи ресторану
    """
    print("=" * 70)
    print("ІМІТАЦІЙНИЙ ПРОТОТИП СИСТЕМИ УПРАВЛІННЯ РЕСТОРАНОМ")
    print("=" * 70)

    # Створення учасників обслуговування
    visitor1 = Visitor("Іван", table_number=5)
    waiter = Waiter("Петро", employee_id=101)
    chef = Chef("Марко", specialization="італійська кухня")

    # Створення столика
    table = Table(table_number=5, capacity=4)

    # Створення замовлення
    order1 = Order(order_id=1001)

    # Додавання позицій до замовлення
    order1.add_item(OrderItem("Паста Карбонара", quantity=2, price=180.00))
    order1.add_item(OrderItem("Салат Цезар", quantity=1, price=120.00))
    order1.add_item(OrderItem("Капучино", quantity=2, price=60.00))

    # Призначення замовлення столику
    table.assign_order(order1)

    # Вивід статусу столика і замовлення
    table.display_table_status()
    order1.display_order()

    # Демонстрація дій учасників
    print("\n" + "=" * 70)
    print("ДЕМОНСТРАЦІЯ ДІЙ УЧАСНИКІВ ОБСЛУГОВУВАННЯ")
    print("=" * 70)

    visitor1.perform_action()
    print()
    waiter.perform_action()
    print()
    chef.perform_action()

    # Зміна статусу замовлення
    print("\n" + "=" * 70)
    print("ОБРОБКА ЗАМОВЛЕННЯ")
    print("=" * 70)
    order1.change_status("прийнято")
    order1.change_status("готується")
    order1.change_status("готово")

    # Обробка оплати
    print("\n" + "=" * 70)
    print("ОБРОБКА ПЛАТЕЖУ")
    print("=" * 70)
    payment_service = PaymentService(payment_method="безконтактна")
    payment_service.process_payment(order1)
    payment_service.confirm_payment(order1)

    # Очистка столика
    print("\n" + "=" * 70)
    print("ЗАВЕРШЕННЯ ОБСЛУГОВУВАННЯ")
    print("=" * 70)
    table.clear_table()
    table.display_table_status()

    # Вивід історії транзакцій
    print("\n" + "=" * 70)
    print("ІСТОРІЯ ТРАНЗАКЦІЙ")
    print("=" * 70)
    for transaction in payment_service.get_transaction_history():
        print(f"Замовлення: #{transaction['order_id']}, Сума: {transaction['amount']:.2f} грн, Статус: {transaction['status']}")

    print("\n" + "=" * 70)
    print("ДЕМОНСТРАЦІЯ ЗАВЕРШЕНА")
    print("=" * 70)


if __name__ == "__main__":
    main()
