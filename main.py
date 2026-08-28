import sqlite3

# 1. Подключение к базе данных (создаётся файл products.db)
conn = sqlite3.connect('products.db')
cursor = conn.cursor()

# 2. Создание таблицы Products
cursor.execute('''
CREATE TABLE IF NOT EXISTS Products (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    Name     TEXT NOT NULL,
    Price    REAL NOT NULL,
    Quantity INTEGER NOT NULL
)
''')
conn.commit()

# 3. Вставка записей в таблицу
products = [
    ('Laptop',  1200.50, 5),
    ('Phone',    800.00, 10),
    ('Tablet',   300.00, 0),
    ('Laptop',  1200.50, 5),
    ('Phone',    800.00, 10),
]

cursor.executemany('''
INSERT INTO Products (Name, Price, Quantity)
VALUES (?, ?, ?)
''', products)
conn.commit()

print("=== После вставки записей ===")
cursor.execute('SELECT * FROM Products')
print(cursor.fetchall())

# 4. Обновление количества товара Laptop до 10
cursor.execute('''
UPDATE Products
SET Quantity = 10
WHERE Name = 'Laptop'
''')
conn.commit()

print("\n=== После обновления Laptop ===")
cursor.execute('SELECT * FROM Products')
print(cursor.fetchall())

# 5. Удаление всех товаров, количество которых равно 0
cursor.execute('''
DELETE FROM Products
WHERE Quantity = 0
''')
conn.commit()

# 6. Вывод финального списка
print("\n=== Финальный результат ===")
cursor.execute('SELECT * FROM Products')
result = cursor.fetchall()
print(result)

# Закрытие соединения
conn.close()