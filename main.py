print("-" * 100)
try:
    a = float(input("Введіть перше число: "))
    b = float(input("Введіть друге число: "))
    result = a / b
    print("Результат ділення:", result)
except ValueError:
    print("Помилка: введене значення не є числом.")
except ZeroDivisionError:
    print("Помилка: ділення на нуль неможливе.")
finally:
    print("Операцію ділення завершено.\n")



print("-" * 100)
numbers = [10, 20, 30, 40, 50]
try:
    index = int(input("Введіть індекс елемента (0–4): "))
    print("Елемент:", numbers[index])
except ValueError:
    print("Помилка: індекс має бути числом.")
except IndexError:
    print("Помилка: індекс виходить за межі списку.")
finally:
    print("Операцію з доступом до списку завершено.\n")



print("-" * 100)
try:
    sales_input = input("Введіть дані про продажі через пробіл: ")
    sales = list(map(float, sales_input.split()))
    total = sum(sales)
    print("Загальна сума продажів:", total)
except ValueError:
    print("Помилка: усі значення повинні бути числами.")
finally:
    print("Обробку продажів завершено.\n")



print("-" * 100)
try:
    num = float(input("Введіть число для обчислення квадратного кореня: "))
    if num < 0:
        raise Exception("Не можна обчислити квадратний корінь від'ємного числа")
    print("Квадратний корінь:", num ** 0.5)   
except ValueError:
    print("Помилка: введене значення не є числом.")
except Exception as e:
    print("Помилка:", e)
finally:
    print("Обчислення завершено.\n")



print("-" * 100)
try:
    product_input = input("Введіть дані про товар (назва, ціна, кількість): ")
    name, price, qty = product_input.split(",")
    name = name.strip()
    price = float(price.strip())
    qty = int(qty.strip())
    print(f"Товар: {name}, ціна: {price}, кількість: {qty}")
except ValueError:
    print("Помилка: введені некоректні дані (ціна або кількість).")
finally:
    print("Парсинг даних завершено.\n")



print("-" * 100)
def connect_to_server(success=True):
    if success:
        return "Підключення успішне!"
    else:
        raise ConnectionError("Помилка підключення")

try:
    message = connect_to_server(success=False)
    print(message)
except ConnectionError:
    print("Не вдалося підключитися до сервера.")
finally:
    print("Спробу завершено.")