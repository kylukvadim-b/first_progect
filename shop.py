[16.11.2026 14:09] Vadim: products = {
    "shampoo": 250,
    "mask": 400,
    "oil": 180,
    "cream": 350
}

quantity = {
    "shampoo": 5,
    "mask": 3,
    "oil": 10,
    "cream": 0
}

while True:
    print("\n==== Магазин ====")
    print("1. Показати товари")
    print("2. Додати товар")
    print("3. Вийти")
    print("4. Видалити товар")
    print("5. Змінити ціну товару")
    print("6. Показати загальну вартість усіх товарів")
    print("7. Звіт про товари")
    print("8. Пошук товару")
    print("9. Кількість товарів")
    print("10. Загальна кількість одиниць товару на складі")
    print("11. Залишок товару на складі")
    print("12. Продати товар")
    print("13. Поповнити склад товаром")

    command = input("Виберіть дію: ")

    # 1. Показати товари
    if command == "1":
        print("Показуємо товари")

        for name, price in products.items():
            print(f"{name} - {price} грн, залишок: {quantity[name]} шт.")

    # 2. Додати товар
    elif command == "2":
        print("Додаємо товар")
        name = input("Введіть назву товару: ").strip()

        if name == "":
            print("Назва не може бути порожньою")

        elif name in products:
            print("Такий товар вже існує")

        else:
            try:
                price = int(input("Введіть ціну товару: "))

                if price > 0:
                    products[name] = price
                    quantity[name] = 0
                    print(f"Товар {name} успішно додано!")
                    print("Початковий залишок: 0 шт.")

                else:
                    print("Ціна повинна бути більшою за 0")

            except ValueError:
                print("Потрібно ввести число!")

    # 3. Вийти
    elif command == "3":
        print("Програму завершено")
        break

    # 4. Видалити товар
    elif command == "4":
        command2 = input("Вкажіть назву товару для видалення: ").strip()

        if command2 in products:
            products.pop(command2)
            quantity.pop(command2)
            print("Товар успішно видалено")

        else:
            print("Товар не знайдено")

    # 5. Змінити ціну товару
    elif command == "5":
        product_name = input("Вкажіть назву товару: ").strip()

        if product_name in products:
            try:
                new_price = int(input("Введіть нову ціну: "))

                if new_price > 0:
                    products[product_name] = new_price
                    print("Ціну успішно змінено")

                else:
                    print("Ціна повинна бути більшою за 0")

            except ValueError:
                print("Потрібно ввести число!")

        else:
            print("Товар не знайдено")

    # 6. Загальна вартість товарів
    elif command == "6":
        total = 0

        for price in products.values():
            total += price

        print(f"Загальна вартість товарів: {total} грн")

    # 7. Звіт про товари
    elif command == "7":
        if len(products) == 0:
            print("У магазині немає товарів")

        else:
            print("Кількість товарів:", len(products))

            largest = 0
            largest_name = ""

            for name, price in products.items():
                if price > largest:
                    largest = price
                    largest_name = name

            print(f"Найдорожчий товар: {largest_name} - {largest} грн")

            cheapest = float("inf")
            cheapest_name = ""

            for name, price in products.items():
                if price < cheapest:
                    cheapest = price
                    cheapest_name = name

            print(f"Найдешевший товар: {cheapest_name} - {cheapest} грн")

            total = 0

            for price in products.values():
                total += price

            average_price = total / len(products)

            print(f"Середня ціна товарів: {average_price:.2f} грн")

    # 8. Пошук товару
    elif command == "8":
        command3 = input("Введіть назву товару: ").strip()
[16.11.2026 14:09] Vadim: if command3 in products:
            print(f"{command3} - {products[command3]} грн")
        else:
            print("Товар не знайдено")

    # 9. Кількість товарів
    elif command == "9":
        print("Кількість товарів:", len(products))

    # 10. Загальна кількість одиниць на складі
    elif command == "10":
        total = 0

        for art in quantity.values():
            total += art

        print(f"Загальна кількість одиниць на складі: {total}")

    # 11. Залишок товару на складі
    elif command == "11":
        product_name2 = input("Введіть назву товару: ").strip()

        if product_name2 == "":
            print("Назва не може бути порожньою")

        elif product_name2 not in products:
            print("Товар не знайдено")

        else:
            print(f"Товар: {product_name2}")
            print(f"Ціна: {products[product_name2]} грн")
            print(f"Кількість на складі: {quantity[product_name2]} шт.")

    # 12. Продати товар
    elif command == "12":
        product_name3 = input("Введіть назву товару: ").strip()

        if product_name3 == "":
            print("Назва не може бути порожньою")

        elif product_name3 not in products:
            print("Товар не знайдено")

        else:
            try:
                sell_quantity = int(input("Скільки одиниць продати? "))

                if sell_quantity <= 0:
                    print("Кількість повинна бути більшою за 0")

                elif sell_quantity > quantity[product_name3]:
                    print("Недостатньо товару на складі!")

                else:
                    quantity[product_name3] -= sell_quantity
                    print("Товар успішно продано!")
                    print(f"Залишок на складі: {quantity[product_name3]} шт.")

            except ValueError:
                print("Потрібно ввести число!")

    # 13. Поповнити склад
    elif command == "13":
        product_name4 = input("Введіть назву товару: ").strip()

        if product_name4 == "":
            print("Назва не може бути порожньою")

        elif product_name4 not in products:
            print("Товар не знайдено")

        else:
            try:
                add_quantity = int(input("Скільки одиниць додати? "))

                if add_quantity > 0:
                    quantity[product_name4] += add_quantity
                    print("Склад успішно поповнено!")
                    print(f"Новий залишок: {quantity[product_name4]} шт.")

                else:
                    print("Кількість повинна бути більшою за 0")

            except ValueError:
                print("Потрібно ввести число!")

    else:
        print("Невідома команда. Виберіть число від 1 до 13.")
