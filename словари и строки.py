# 1. Очистка и регистр

print("Задание 1")

text = "  Привет, Python! "
text = text.strip()

print(text)
print(text.upper())
print(text.lower())


#2. Индексы и срезы

print("\nЗадание 2")

word = "программа"

print(word[0])
print(word[-1])
print(word[:3])
print(word[::-1])


# Задание 3.

print("\nЗадание 3")

text = "Иванов Иван Иванович"
parts = text.split()

for part in parts:
    print(part)

result = " | ".join(parts)

print(result)


#4. Каталог товаров

print("\nЗадание 4")

products = {"яблоко": 80, "груша": 120}

products["слива"] = 150
products["яблоко"] = 90

del products["груша"]

print(products)
print(len(products))


#5. Профиль студента

print("\nЗадание 5")

student = {"name": "Аня", "group": "ИВТ-21"}

print(student["name"])
print(student.get("age", "не указан"))
print("group" in student)


#6. Успешные результаты

print("\nЗадание 6")

scores = {"Аня": 85, "Борис": 54, "Вера": 91}

for name, score in scores.items():
    if score >= 60:
        print(name, "–", score)


#7. Подсчёт городов

print("\nЗадание 7")

text = "москва казань москва"
cities = text.split()

counts = {}

for city in cities:
    counts[city] = counts.get(city, 0) + 1

for city, count in counts.items():
    print(city, count)
