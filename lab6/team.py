import json

try:
    with open("../lab4/employees.json", "r", encoding="utf-8") as file:
        employees = json.load(file)
except FileNotFoundError:
    print("ОШИБКА: Файл ../lab4/employees.json не найден!")
    print("Проверь, что файл лежит в папке lab4 (на уровень выше lab6).")
    exit()


print("--- Сотрудники ---")
for emp in employees:
    
    print(f"{emp['name']} {emp['position']}")


print("\n--- Зарплата > 600 000 ---")
high_salary_names = [] 
for emp in employees:
    if emp['salary'] > 600000:
        high_salary_names.append(emp['name']) 
print(high_salary_names)
print(f"Количество имен в списке: {len(high_salary_names)}")


print("\n--- Сотрудники по отделам ---")
departments_dict = {} 
for emp in employees:
    dep_id = emp['department_id']
    
    if dep_id in departments_dict:
        departments_dict[dep_id] += 1
    else:
        departments_dict[dep_id] = 1

print(departments_dict)


print("\n--- Средняя зарплата ---")
total_salary = 0
for emp in employees:
    total_salary += emp['salary']


average = round(total_salary / len(employees))
print(f"Средняя зарплата: {average}")