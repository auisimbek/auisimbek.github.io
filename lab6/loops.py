print("--- Задача 2: Таблица госпошлины ---")


def fee(amount):
    if amount <= 100000:
        return 2000
    elif amount <= 200000:
        return 2000 + (amount - 100000) * 0.01
    else:
        return 3000 + (amount - 200000) * 0.005


for amount in range(100000, 1000001, 100000):
    print(amount, fee(amount))



print("\n--- Задача 3: График погашения ---")

while True:
    try:
        debt = int(input("Введите сумму долга: "))
        payment = int(input("Введите платеж в месяц: "))
        break  
    except ValueError:
        print("Нужно ввести число")

month = 1
while debt > 0:
    if payment >= debt:
        debt = 0
    else:
        debt -= payment
    print(f"Месяц {month} осталось {debt}")
    month += 1

print(f"Выплачено за {month - 1} мес.")



print("\n--- Задача 4: Штрафы до нуля ---")

count = 0
total_sum = 0
max_fine = 0

while True:
    try:
        fine = int(input("Введите сумму штрафа (0 для выхода): "))
    except ValueError:
        print("Нужно ввести число")
        continue  
    if fine == 0:
        break  

    count += 1
    total_sum += fine
    
    if fine > max_fine:
        max_fine = fine

print(f"Штрафов: {count}")
print(f"Сумма: {total_sum}")
print(f"Наибольший: {max_fine}")