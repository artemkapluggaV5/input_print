#Попроси пользователя ввести своё имя и выведи приветствие:
name = input("Enter your name: ")
print(f"Привет,", name)

#Попроси ввести возраст.
#Вычисли и выведи примерный год рождения (предположим, что сейчас 2025 год).

age = int(input("Enter your age: "))
birth_year = 2025 - age
print(f"Вы родились в {birth_year} году")


#Попроси ввести два числа.
#Найди их сумму и выведи результат в формате:

num1 = int(input("Enter your first number: "))
num2 = int(input("Enter your second number: "))
print(f"{num1} + {num2} = {num1 + num2}")

#Попроси ввести три оценки.
#Вычисли и выведи среднее значение с пояснением:

grade1 = int(input("Enter your first grade: "))
grade2 = int(input("Enter your second grade: "))
grade3 = int(input("Enter your third grade: "))
avg = (grade1 + grade2 + grade3) / 3
print(f"Срдений балл: {avg}")

#Попроси ввести любую строку и выведи:
#её длину,
#строку в верхнем регистре,
#строку в нижнем регистре.

text = input("Enter your text: ")
print(f"Длина: {len(text)}")
print(f"В верхнем регистре: {text.upper()}")
print(f"В нижнем регистре: {text.lower()}")

#Попроси ввести сумму в евро.
#Переведи в рубли, если курс 1 евро = 100 рублей.
euros = int(input("Enter your Euros: "))
rubles = euros * 100
print(f"{euros} Евро = {rubles} рублей")

#Попроси ввести имя, возраст и город.
#Выведи красиво оформленное сообщение с использованием f-строки:

name = input("Введите имя: ")
age = input("Введите возраст: ")
city = input("Введите город: ")
print(f"Меня зовут {name}, мне {age} года, я из города {city}")

#Попроси пользователя ввести текущий год и год рождения.
#Вычисли возраст и выведи:

current_year = int(input("Введите текущий год: "))
birth_year = int(input("Введите год рождения: "))
user_age = current_year - birth_year
print(f"Вам {user_age} года")

#Попроси ввести длину и ширину.
#Вычисли и выведи площадь:

length = int(input("Введите длину: "))
width = int(input("Введите ширину: "))
area = length * width
print(f"Площадь прямоугольника: {area}")

#Попроси пользователя ввести:
#имя,
#фамилию,
#возраст,
#профессию.

first_name = input("Введите имя: ")
last_name = input("Введите фамилию: ")
age = input("Введите возраст: ")
profession = input("Введите профессию: ")
print("\n=== АНКЕТА ===")
print(f"Имя: {first_name}")
print(f"Фамилия: {last_name}")
print(f"Возраст: {age}")
print(f"Профессия: {profession}")