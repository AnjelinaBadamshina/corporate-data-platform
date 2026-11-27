import duckdb

con = duckdb.connect()

CSV = "data/raw/companies.csv"

# 1. Чтение всего CSV
print("=== Все организации ===")
print(con.execute(f"""
    SELECT * FROM read_csv_auto('{CSV}')
""").fetchdf().to_string(index=False))

# 2. Выбор полей
print("\n=== Название, город, численность ===")
print(con.execute(f"""
    SELECT name, city, employees
    FROM read_csv_auto('{CSV}')
""").fetchdf().to_string(index=False))

# 3. Фильтр > 200
print("\n=== employees > 200 ===")
print(con.execute(f"""
    SELECT name, industry, city, employees
    FROM read_csv_auto('{CSV}')
    WHERE employees > 200
""").fetchdf().to_string(index=False))

# 4. Фильтр >= 200
print("\n=== employees >= 200 ===")
print(con.execute(f"""
    SELECT name, industry, city, employees
    FROM read_csv_auto('{CSV}')
    WHERE employees >= 200
""").fetchdf().to_string(index=False))

# 5. Сортировка
print("\n=== Сортировка по убыванию ===")
print(con.execute(f"""
    SELECT name, city, employees
    FROM read_csv_auto('{CSV}')
    ORDER BY employees DESC
""").fetchdf().to_string(index=False))

# 6. Топ-3
print("\n=== Топ-3 по численности ===")
print(con.execute(f"""
    SELECT name, city, employees
    FROM read_csv_auto('{CSV}')
    ORDER BY employees DESC
    LIMIT 3
""").fetchdf().to_string(index=False))

# 7. Итоговый запрос: >= 150, топ-3
print("\n=== Итоговый запрос: employees >= 150, топ-3 ===")
print(con.execute(f"""
    SELECT name, industry, employees
    FROM read_csv_auto('{CSV}')
    WHERE employees >= 150
    ORDER BY employees DESC
    LIMIT 3
""").fetchdf().to_string(index=False))

con.close()