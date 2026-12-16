
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Връзка с базата данни
def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

# Създаване на таблицата
def create_table():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            price REAL NOT NULL,
            quantity INTEGER NOT NULL,
            category TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

# Начална страница - всички продукти
@app.route("/")
def index():
    conn = get_db_connection()
    products = conn.execute(
        "SELECT * FROM products"
    ).fetchall()
    conn.close()

    return render_template("index.html", products=products)

# Добавяне на продукт
@app.route("/add", methods=["GET", "POST"])
def add_product():
    if request.method == "POST":
        name = request.form["name"]
        description = request.form["description"]
        price = request.form["price"]
        quantity = request.form["quantity"]
        category = request.form["category"]

        conn = get_db_connection()
        conn.execute("""
            INSERT INTO products
            (name, description, price, quantity, category)
            VALUES (?, ?, ?, ?, ?)
        """, (name, description, price, quantity, category))

        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("add_product.html")

# Редактиране на продукт
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_product(id):
    conn = get_db_connection()

    product = conn.execute(
        "SELECT * FROM products WHERE id = ?", (id,)
    ).fetchone()

    if product is None:
        conn.close()
        return "Продуктът не е намерен", 404

    if request.method == "POST":
        conn.execute("""
            UPDATE products
            SET name = ?, description = ?, price = ?,
                quantity = ?, category = ?
            WHERE id = ?
        """, (
            request.form["name"],
            request.form["description"],
            request.form["price"],
            request.form["quantity"],
            request.form["category"],
            id
        ))

        conn.commit()
        conn.close()

        return redirect("/")

    conn.close()
    return render_template("edit_product.html", product=product)

# Изтриване на продукт
@app.route("/delete/<int:id>", methods=["POST"])
def delete_product(id):
    conn = get_db_connection()

    conn.execute(
        "DELETE FROM products WHERE id = ?", (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    create_table()
    app.run(debug=True)
