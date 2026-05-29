total_orders_count = int(input("Введите кол-во заказов: "))

# Словарь для хранения информации о покупателях и их заказах
customer_orders_database = {}

for order_index in range(total_orders_count):
    order_info = input(f"{order_index + 1} заказ: ").split()

    customer_name = order_info[0]  # Имя покупателя
    pizza_type = order_info[1]  # Название пиццы
    pizza_quantity = int(order_info[2])  # Количество пицц

    # Если покупатель новый, создаем для него запись
    if customer_name not in customer_orders_database:
        customer_orders_database[customer_name] = {}

    # Если пицца уже была в заказе, добавляем к существующему количеству
    # Если нет - создаем новую запись
    if pizza_type in customer_orders_database[customer_name]:
        customer_orders_database[customer_name][pizza_type] += pizza_quantity
    else:
        customer_orders_database[customer_name][pizza_type] = pizza_quantity

# Выводим отсортированный список покупателей и их заказов
for client in sorted(customer_orders_database.keys()):
    print(f"{client}:")

    # Сортируем пиццы каждого покупателя по алфавиту
    for pizza_name in sorted(customer_orders_database[client].keys()):
        total_pizzas = customer_orders_database[client][pizza_name]
        print(f"    {pizza_name}: {total_pizzas}")