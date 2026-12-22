# Практическое занятие №1

import math
import sys


print("ЗАДАНИЕ 1. ЗНАКОМСТВО С ЯЗЫКОМ")

# 1.1
print("\n1.1")
a = 42
b = 4_2
c = 0b101010
d = 0b00101010
e = 0o52
f = 0o00052
g = 0x2A
h = 0x2a
i = 42.0
j = 4.2e1
print(a, b, c, d, e, f, g, h, i, j)

# 1.2
print("\n1.2")
large_integer = 10 ** 1000
print("Количество цифр в большом целом числе:", len(str(large_integer)))
print("Максимальное конечное значение float:", sys.float_info.max)
print("Удвоенное максимальное значение float:", sys.float_info.max * 2)

# 1.3
print("\n1.3")
print(divmod(17, 5))

# 1.4
print("\n1.4")
a = 10.0
for _ in range(100):
    a -= 0.1
print("Результат:", a)
print("Шестнадцатеричная запись 0.1:", (0.1).hex())
print("Точное отношение для сохраненного float 0.1:", (0.1).as_integer_ratio())

# 1.5
print("\n1.5")
z = 1
z <<= 40
print("Показатель степени:", z)
print("Приблизительный объем памяти для 2 ** z (ГиБ):", z / 8 / 1024 ** 3)
# Выражение 2 ** z намеренно не вычисляется: результат потребовал бы около 128 ГиБ памяти.

# 1.6
print("\n1.6")
i = 0
while i < 10:
    print(i)
    i += 1

# 1.7
print("\n1.7")
print((True * 2 + False) * -True)

# 1.8
print("\n1.8")
x = 5
print(1 < x < 10)
x = 5
print(1 < (x < 10))


print("\nЗАДАНИЕ 2. СООБЩЕНИЯ ОБ ОШИБКАХ")


def show_error(number, code):
    print(f"\n{number}")
    try:
        exec(code, {"math": math})
    except Exception as error:
        if isinstance(error, SyntaxError):
            print(f"{type(error).__name__}: {error.msg}")
        else:
            print(f"{type(error).__name__}: {error}")


# 2.1
show_error("2.1", 'if True print("Привет")')

# 2.2
show_error("2.2", "42 = x")

# 2.3
show_error("2.3", "print(unknown_variable)")

# 2.4
show_error("2.4", 'text = "Привет')

# 2.5
show_error("2.5", 'print(3 + "4")')

# 2.6
show_error("2.6", 'if True:\nprint("Привет")')

# 2.7
show_error("2.7", 'if True:\n    print("Первое")\n  print("Второе")')

# 2.8
show_error("2.8", "math.sqrt(-1)")

# 2.9
show_error("2.9", "math.exp(1000)")
