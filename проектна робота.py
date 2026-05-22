import math

history = []

def get_numbers():
    count = int(input("Скільки чисел хочете ввести? "))

    numbers = []

    for i in range(count):
        num = float(input(f"Введіть число {i+1}: "))
        numbers.append(num)

    return numbers

def show_menu():
    print("\n===== ПРОДВИНУТИЙ КАЛЬКУЛЯТОР =====")
    print("1. Додавання")
    print("2. Віднімання")
    print("3. Множення")
    print("4. Ділення")
    print("5. Степінь")
    print("6. Квадратний корінь")
    print("7. Відсоток")
    print("8. Синус")
    print("9. Косинус")
    print("10. Тангенс")
    print("11. Логарифм")
    print("12. Факторіал")
    print("13. Історія")
    print("0. Вихід")

while True:

    show_menu()
    choice = input("Оберіть дію: ")

    try:

        if choice == "1":
            numbers = get_numbers()
            result = sum(numbers)
            operation = f"Сума {numbers} = {result}"

        elif choice == "2":
            numbers = get_numbers()

            result = numbers[0]

            for num in numbers[1:]:
                result -= num

            operation = f"Віднімання {numbers} = {result}"

        elif choice == "3":
            numbers = get_numbers()

            result = 1

            for num in numbers:
                result *= num

            operation = f"Множення {numbers} = {result}"

        elif choice == "4":
            numbers = get_numbers()

            result = numbers[0]

            for num in numbers[1:]:

                if num == 0:
                    print("Помилка: ділення на нуль!")
                    result = None
                    break

                result /= num

            if result is None:
                continue

            operation = f"Ділення {numbers} = {result}"

        elif choice == "5":
            a = float(input("Число: "))
            b = float(input("Степінь: "))
            result = a ** b
            operation = f"{a}^{b}={result}"

        elif choice == "6":
            a = float(input("Число: "))

            if a < 0:
                print("Неможливо")
                continue

            result = math.sqrt(a)
            operation = f"√{a}={result}"

        elif choice == "7":
            a = float(input("Число: "))
            b = float(input("Відсоток: "))
            result = a*b/100
            operation = f"{b}% від {a}={result}"

        elif choice == "8":
            a = float(input("Кут: "))
            result = math.sin(math.radians(a))
            operation = f"sin({a})={result}"

        elif choice == "9":
            a = float(input("Кут: "))
            result = math.cos(math.radians(a))
            operation = f"cos({a})={result}"

        elif choice == "10":
            a = float(input("Кут: "))
            result = math.tan(math.radians(a))
            operation = f"tan({a})={result}"

        elif choice == "11":
            a = float(input("Число: "))

            if a <= 0:
                print("Логарифм неможливий")
                continue

            result = math.log10(a)
            operation = f"log({a})={result}"

        elif choice == "12":
            a = int(input("Число: "))

            if a < 0:
                print("Неможливо")
                continue

            result = math.factorial(a)
            operation = f"{a}!={result}"

        elif choice == "13":
            print("\nІСТОРІЯ:")

            for item in history:
                print(item)

            continue

        elif choice == "0":
            print("Калькулятор закрито")
            break

        else:
            print("Невірний вибір")
            continue

        print("Результат:", result)
        history.append(operation)

    except:
        print("Помилка введення")
