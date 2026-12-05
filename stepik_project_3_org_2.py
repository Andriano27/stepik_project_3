# множества
dict_sets_translate = {"множество": "set",
                       "подмножество": "subset",
                       "надмножество": "superset",
                       "нестрогое подмножество": "nonstrict subset",
                       "строгое подмножество": "strict subset",
                       "пустое множество": "empty set",
                       }

def complex_number(r: float, r2: float) -> complex:
    i = -1 ** 0.5  # Мнимое число
    c = r + r2 * i
    return complex(c)
if __name__ == '__main__':
    print(complex_number(1.414213562, 0.3333))  # (1.080913562+0j)


import math
result = math.pi / 2
print(result)


import math
a = float(input("Введите a: "))
b = float(input("Введите b: "))
c = float(input("Введите c: "))
if a == 0:
    print("Это не квадратное уравнение (a не должно быть равно 0)")
else:
    d = b**2 - 4 * a * c
    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2 * a)
        x2 = (-b - math.sqrt(d)) / (2 * a)
        print(f"Два корня: x1 = {x1}, x2 = {x2}")
    elif d == 0:
        x = -b / (2 * a)
        print(f"Один корень: x = {x}")
    else:
        print("Действительных корней нет")

