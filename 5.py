n = 7

numbers = []
for i in range(1, n + 1):
    num = float(input(f"Введите число {i}: "))
    numbers.append(num)

maximum = max(numbers)
minimum = min(numbers)
average = sum(numbers) / n

count_greater_than_avg = 0
for num in numbers:
    if num > average:
        count_greater_than_avg += 1

print("Результаты:")
print(f"Максимальное: {maximum}")
print(f"Минимальное: {minimum}")
print(f"Среднее: {average}")
print(f"Чисел больше среднего: {count_greater_than_avg}")
