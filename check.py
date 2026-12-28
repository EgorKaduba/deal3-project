import sqlite3, sys, os, re

errors = []

# 1. База существует
if not os.path.exists("shop.db"):
    errors.append("Нет файла shop.db в папке проекта")
    print("❌ Дело 3 не сдано:")
    for e in errors: print("  -", e)
    sys.exit(1)

# 2. В базе есть таблица products и данные не тронуты
conn = sqlite3.connect("shop.db")
cur = conn.cursor()
try:
    cur.execute("SELECT id, name, category, price, discount FROM products")
    rows = cur.fetchall()
except Exception as e:
    errors.append(f"Ошибка при чтении таблицы products: {e}")
    rows = []

# 3. Ожидаемые товары со скидкой (категория 'Праздник' или price > 1000)
expected = set()
for row in rows:
    _id, name, category, price, discount = row
    if (category == "Праздник" or price > 1000):
        expected.add((_id, name))

# 4. Проверяем report.md (если есть)
report_path = "report.md"
if not os.path.exists(report_path):
    errors.append("Нет файла report.md с отчётом команды")
else:
    with open(report_path, encoding="utf-8") as f:
        report = f.read()
    # Проверяем, что есть SQL-запрос
    if "SELECT" not in report.upper():
        errors.append("В report.md нет SQL-запроса")
    # Проверяем, что упомянуты все ожидаемые товары (по имени)
    for _id, name in expected:
        if name not in report:
            errors.append(f"В report.md не упомянут товар: {name} (id={_id})")

conn.close()

if errors:
    print("❌ Дело 3 не сдано:")
    for e in errors:
        print("  -", e)
    sys.exit(1)
else:
    print("✅ Дело 3 сдано! Молодцы.")
    sys.exit(0)