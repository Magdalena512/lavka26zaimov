
import sqlite3

# Създаване на база данни
conn = sqlite3.connect("shop.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT,
    price REAL NOT NULL,
    quantity INTEGER NOT NULL
)
""")

conn.commit()


# Добавяне на продукт
def add_product():
    print("\n--- ДОБАВЯНЕ НА ПРОДУКТ ---")

    name = input("Име: ")
    description = input("Описание: ")

    try:
        price = float(input("Цена (лв.): "))
        quantity = int(input("Количество: "))

        if price < 0 or quantity < 0:
            print("Цената и количеството не могат да са отрицателни!")
            return

        cursor.execute("""
        INSERT INTO products (name, description, price, quantity)
        VALUES (?, ?, ?, ?)
        """, (name, description, price, quantity))

        conn.commit()
        print("Продуктът е добавен успешно!")

    except ValueError:
        print("Моля, въведи правилна цена и количество!")


# Показване на продуктите
def show_products():
    print("\n--- ВСИЧКИ ПРОДУКТИ ---")

    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    if not products:
        print("Няма добавени продукти.")
        return

    for p in products:
        print("-------------------------")
        print("ID:", p[0])
        print("Име:", p[1])
        print("Описание:", p[2])
        print("Цена:", f"{p[3]:.2f}", "лв.")
        print("Количество:", p[4])


# Търсене на продукт
def search_product():
    name = input("\nВъведи име за търсене: ")

    cursor.execute(
        "SELECT * FROM products WHERE name LIKE ?",
        ('%' + name + '%',)
    )

    products = cursor.fetchall()

    if not products:
        print("Няма намерен продукт.")
        return

    for p in products:
        print(f"ID: {p[0]} | {p[1]} | {p[3]:.2f} лв. | Брой: {p[4]}")


# Редактиране на продукт
def edit_product():
    try:
        product_id = int(input("ID на продукта: "))

        cursor.execute(
            "SELECT * FROM products WHERE id = ?",
            (product_id,)
        )

        product = cursor.fetchone()

        if not product:
            print("Продуктът не е намерен!")
            return

        name = input(f"Ново име [{product[1]}]: ") or product[1]
        description = input(f"Ново описание [{product[2]}]: ") or product[2]

        price_input = input(f"Нова цена [{product[3]}]: ")
        quantity_input = input(f"Ново количество [{product[4]}]: ")

        price = float(price_input) if price_input else product[3]
        quantity = int(quantity_input) if quantity_input else product[4]

        if price < 0 or quantity < 0:
            print("Невалидна цена или количество!")
            return

        cursor.execute("""
        UPDATE products
        SET name = ?, description = ?, price = ?, quantity = ?
        WHERE id = ?
        """, (name, description, price, quantity, product_id))

        conn.commit()
        print("Продуктът е редактиран!")

    except ValueError:
        print("Невалидни данни!")


# Изтриване на продукт
def delete_product():
    try:
        product_id = int(input("ID на продукта за изтриване: "))

        cursor.execute(
            "SELECT name FROM products WHERE id = ?",
            (product_id,)
        )

        product = cursor.fetchone()

        if not product:
            print("Продуктът не е намерен!")
            return

        confirm = input(f"Изтриване на {product[0]}? (да/не): ")

        if confirm.lower() == "да":
            cursor.execute(
                "DELETE FROM products WHERE id = ?",
                (product_id,)
            )
            conn.commit()
            print("Продуктът е изтрит!")

    except ValueError:
        print("Моля, въведи правилно ID!")


# Продажба на продукт
def sell_product():
    try:
        product_id = int(input("ID на продукта: "))
        amount = int(input("Продадено количество: "))

        if amount <= 0:
            print("Количеството трябва да е положително!")
            return

        cursor.execute(
            "SELECT name, price, quantity FROM products WHERE id = ?",
            (product_id,)
        )

        product = cursor.fetchone()

        if not product:
            print("Продуктът не е намерен!")
            return

        name, price, quantity = product

        if amount > quantity:
            print("Няма достатъчно наличност!")
            return

        new_quantity = quantity - amount

        cursor.execute("""
        UPDATE products
        SET quantity = ?
        WHERE id = ?
        """, (new_quantity, product_id))

        conn.commit()

        total = price * amount

        print("\n--- ПРОДАЖБА ---")
        print("Продукт:", name)
        print("Брой:", amount)
        print(f"Единична цена: {price:.2f} лв.")
        print(f"Общо: {total:.2f} лв.")
        print("Оставаща наличност:", new_quantity)

    except ValueError:
        print("Невалидни данни!")


# Главно меню
def main():
    while True:
        print("\n==========================")
        print("       МОЯТА ЛАВКА")
        print("==========================")
        print("1. Добави продукт")
        print("2. Покажи всички продукти")
        print("3. Търси продукт")
        print("4. Редактирай продукт")
        print("5. Изтрий продукт")
        print("6. Продай продукт")
        print("0. Изход")
        print("==========================")

        choice = input("Избери опция: ")

        if choice == "1":
            add_product()

        elif choice == "2":
            show_products()

        elif choice == "3":
            search_product()

        elif choice == "4":
            edit_product()

        elif choice == "5":
            delete_product()

        elif choice == "6":
            sell_product()

        elif choice == "0":
            print("Благодарим! Довиждане!")
            break

        else:
            print("Невалиден избор!")


if __name__ == "__main__":
    try:
        main()
    finally:
        conn.close()

