import sqlite3


conn = sqlite3.connect("project.db")
cursor = conn.cursor()


cursor.execute("""
    SELECT t.title, c.name, t.subject, t.signed_year
    FROM treaties t
    JOIN countries c ON t.country_id = c.country_id
    ORDER BY t.signed_year DESC
""")

rows = cursor.fetchall()

print("=== Двусторонние договоры Республики Казахстан ===\n")

for row in rows:
    title, country, subject, year = row
    print(f"• {title}")
    print(f"  Страна: {country}")
    print(f"  Тема: {subject}")
    print(f"  Год: {year}")
    print("-" * 50)

print(f"\nВсего договоров: {len(rows)}")

conn.close()
