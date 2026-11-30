# для Кости решать задачи
a = int(input())
b = int(input())
c = a % b
d = a // b
print(c)
print(d)


empty_tuple = ()                                     # пустой кортеж
point = (1.5, 6.0)                                   # кортеж из двух чисел(такой кортеж удобно использовать
# для представления точки на координатной плоскости);
names = ('Timur', 'Ruslan', 'Roman')                 # кортеж из трех строк
info = ('Timur', 'Guev', 28, 170, 60, False)         # кортеж из 6 элементов разных типов
nested_tuple = (('one', 'two'), ['three', 'four'])   # кортеж из кортежа и списка

#  () # пустой кортеж
#  tuple() # создание кортежа
#  переменная = (1,) # присваивание переменной, кортежа из одного элемента
#  len(кортеж) # возвращает количество элементов кортежа
#  кортеж[индекс] # обращение к элементу кортежа по индексу
#  кортеж[:] # срез кортежа по индексам
#  кортеж = кортеж1 + кортеж2 # объединение кортежей
#  in # оператор проверки вхождения элемента в кортеж
#  not in # оператор проверки не вхождения элемента
#  кортеж.count(значение) # количество элементов в кортеже с указанным значением
#  кортеж.index(значение, индекс_старт, индекс_стоп) # индекс первого найденного элемента с указанным значением.
#  Необязательные параметры: начало поиска и конец поиска.

#  сорт_кортеж = tuple(sorted(не_сорт_кортеж)) # сортировка кортежа. Функция sorted - сортирует кортеж,
#  но возвращает список, а tuple - обратно из списка в кортеж.

#  строка = ''.join(кортеж) # преобразует кортеж в строку, при условии, что элементы кортежа имеют тип str.
#  Иначе их надо будет предварительно преобразовать.


numbers = ((0, (9, 2)), (1, (4, 6, 3), (5, 2, 3), 8, 3))
print(numbers[0][1][1])

# Используя операторы конкатенации (+) и умножения кортежа на число (*), дополните приведенный ниже код
# так, чтобы он вывел кортеж:(1, 2, 3, 1, 2, 3, 6, 6, 6, 6, 6, 6, 6, 6, 6, 7, 8, 9, 10, 11, 12, 13)
numbers1 = (1, 2, 3)
numbers2 = (6,)
numbers3 = (7, 8, 9, 10, 11, 12, 13)
print((numbers1 * 2) + (numbers2 * 9) + numbers3)


# Вам доступен кортеж numbers. Напишите программу, которая выводит сумму минимального и максимального
# элементов кортежа numbers.
numbers = (12.5, 3.1415, 2.718, 9.8, 1.414, 1.1618, 1.324)
n1 = min(numbers)
n2 = max(numbers)
num = (n1, n2)
print(sum(num))


numbers = (12.5, 3.1415, 2.718, 9.8, 1.414, 1.1618, 1.324)
print(sum((min(numbers), max(numbers))))


numbers = (12.5, 3.1415, 2.718, 9.8, 1.414, 1.1618, 1.324)
min_n = numbers[0]
max_n = numbers[0]
for i in numbers:
    if i < min_n:
        min_n = i
    if i > max_n:
        max_n = i
print(min_n + max_n)


# Вам доступен кортеж countries. Напишите программу, которая выводит индекс строки 'Slovenia' в кортеже
# countries.
countries = ('Russia', 'Argentina', 'Spain', 'Slovakia', 'Canada', 'Slovenia', 'Italy')
position = countries.index('Slovenia')
print(position)


# Вам доступен кортеж countries. Напишите программу, которая выводит количество вхождений строки
# 'Spain' в кортеж countries.
countries = ('Mexico', 'New Zealand', 'Spain', 'Poland', 'Latvia', 'Spain')
print(countries.count('Spain'))


# Вам доступны переменные city_name и city_year. В переменной city_name содержится строка – название
# города (например, Владикавказ), а в переменной city_year содержится число – год основания города
# (например, 1784). Напишите программу, которая выводит кортеж из значений этих двух переменных
# (сначала название города, затем год основания).
city_name = 'Владикавказ'
city_year = 1784
city = (city_name, city_year)
print(city)


# Вам доступен список tuples. Напишите программу, которая выводит список, содержащий только непустые
# кортежи исходного списка tuples, не меняя порядка их следования.
tuples = [(1, 2), (), (3,), ()]
new_tuples = []
for i in tuples:
    if len(i) > 0:
        new_tuples.append(i)
print(new_tuples)


tuples = [(1, 2), (), (3,), ()]
non_empty_tuples = [i for i in tuples if i != ()]  # используем списочное выражение
print(non_empty_tuples)


# Вам доступен список tuples. Напишите программу, которая выводит список кортежей на основе списка
# tuples с последним элементом каждого кортежа, замененным на число 100.
tuples = [(46, 82), (75,), (3, -4, -10)]
new_tuples = [tuples[i][:-1] + (100,) for i in range(len(tuples))]
print(new_tuples)


tuples = [(46, 82), (75,), (3, -4, -10)]
new_tuples = [i[:-1] + (100,) for i in tuples]  # берем каждый элемент списка tuples(каждый кортеж) и
# берем его без последнего элемента по индексу([:-1]) и прибавляем к нему другой кортеж((100,)).
print(new_tuples)  # печатаем новый кортеж.


tuples = [(46, 82), (75,), (3, -4, -10)]
new_tuples = []
for c in tuples:  # идем по элементам списка(по кортежам)
    k = list(c)  # каждый элемент списка кортеж 'с' преобразуем в список 'к'
    k[-1] = 100  # последний элемент каждого списка 'к' по индексу заменяем на число 100.
    new_tuples.append(tuple(k))  # в новый список добавляем элементы 'к', переведенные в кортеж.
print(new_tuples)


tuples = [(46, 82), (75,), (3, -4, -10)]
for i in range(len(tuples)):
    tuples[i] = list(tuples[i])
    tuples[i][-1] = 100
    tuples[i] = tuple(tuples[i])
print(tuples)

# Что покажет приведенный ниже код?
poets = [
    ('Есенин', 13),
    ('Тургенев', 14),
    ('Маяковский', 28),
    ('Лермонтов', 20),
    ('Фет', 15),
]
for i in range(len(poets)):
    for j in range(i + 1, len(poets)):
        if poets[i][1] > poets[j][1]:
            poets[i], poets[j] = poets[j], poets[i]
print(poets[0])
print(poets[-1])


poets = [
    ('Есенин', 13),
    ('Тургенев', 14),
    ('Маяковский', 28),
    ('Лермонтов', 20),
    ('Фет', 15),
]
sorted_poets = sorted(poets, key=lambda x: x[1])  # ключ указывает, по какому индексу сортировать
print(sorted_poets[0])
print(sorted_poets[-1])


# Что покажет приведенный ниже код?
poets = [
    ('Тургенев', 14),
    ('Есенин', 13),
    ('Маяковский', 28),
    ('Фет', 15),
    ('Лермонтов', 20),
]
for i in range(len(poets)):
    for j in range(i + 1, len(poets)):
        if poets[i] > poets[j]:
            poets[i], poets[j] = poets[j], poets[i]
print(poets[0])
print(poets[-1])


poets = [
    ('Тургенев', 14),
    ('Есенин', 13),
    ('Маяковский', 28),
    ('Фет', 15),
    ('Лермонтов', 20),
]
sorted_poets = sorted(poets)  # сортирует по первым буквам фамилий по алфавиту.
print(sorted_poets[0])
print(sorted_poets[-1])


# Программист Тимур написал программу для работы с биографическими данными русских поэтов.
# Данные содержатся в кортежах вида (фамилия, год рождения, город рождения). В процессе работы программы
# в некотором кортеже poet_data обнаружилась ошибка: ('Пушкин', 1799, 'Санкт-Петербург').
# Тут неверно указано место рождения, ведь Александр Пушкин родился в Москве. Исправить.
poet_data = ('Пушкин', 1799, 'Санкт-Петербург')
list1 = list(poet_data)
list1[2] = 'Москва'
poet_data = tuple(list1)
print(poet_data)


poet_data = ('Пушкин', 1799, 'Санкт-Петербург')
poet_data = poet_data[:-1] + ('Москва',)
print(poet_data)


# Вам доступен кортеж numbers. Напишите программу, которая выводит произведение элементов кортежа numbers.
numbers = (1, -4, 3, 2, 5, 7)
count = 1
for i in numbers:
    count *= i
print(count)


numbers = (2, 3, 5, 7, -11, 13, 17, 19, 23, 29, 31, -6, 41, 43, 47, 53, 59, 61, -96, 71, 1000, -1)
x = 1
print([x := x * i for i in numbers][-1])


# Вам доступна строка data. Напишите программу, которая выводит кортеж, состоящий из символов строки data.
data = 'Python для продвинутых!'
data_tuple = tuple(data)
print(data_tuple)


# Вам доступен кортеж numbers. Напишите программу, которая выводит список, содержащий средние
# арифметические значения чисел каждого вложенного кортежа в заданном кортеже кортежей numbers.
numbers = ((10, 10, 10, 12), (30, 45, 56, 45), (81, 80, 39, 32), (1, 2, 3, 4), (90, 10))
result = []
for i in numbers:
    result.append(list(i))
averages = []
for j in result:
    averages.append(sum(j)/len(j))
print(averages)


numbers = ((10, 10, 10, 12), (30, 45, 56, 45), (81, 80, 39, 32), (1, 2, 3, 4), (90, 10))
result = [list(i) for i in numbers]
averages = [sum(j)/len(j) for j in result]
print(averages)


numbers = ((10, 10, 10, 12), (30, 45, 56, 45), (81, 80, 39, 32), (1, 2, 3, 4), (90, 10))
result = [list(i) for i in numbers]
for idx in range(len(result)):
    result[idx] = sum(result[idx] / len(result[idx]))
print(result)


numbers = ((10, 10, 10, 12), (30, 45, 56, 45), (81, 80, 39, 32), (1, 2, 3, 4), (90, 10))
print([sum(i) / len(i) for i in numbers])


average_values = [sum(tup) / len(tup) for tup in numbers]
print(average_values)


# Уравнение параболы имеет вид y = ax*2+bx+c, где a ≠ 0. Напишите программу, которая по введенным значениям
# a, b, c определяет и выводит вершину параболы. На вход программе подаются три целых числа, каждое на
# отдельной строке. Программа должна вывести координаты вершины параболы. Координаты вершины параболы
# y=ax*2+bx+c имеют вид (−b/2a;4ac−b*2/4a)
a = int(input())
b = int(input())
c = int(input())
x = -b / (2 * a)
y = (4 * a * c - b ** 2) / (4 * a)
print((x, y))


a, b, c = [int(input()) for _ in range(3)]
x0 = -b / (2 * a)
y0 = (4 * a * c - b**2) / (4 * a)
vertex = (x0, y0)
print(vertex)


def parabola_vertex(a, b, c):
    x = -(b / (2 * a))
    y = (4 * a * c - b**2) / (4 * a)
    return x, y
print(parabola_vertex(int(input()), int(input()), int(input())))


a, b, c = int(input()),  int(input()),  int(input())
print((-b / (2 * a), (4 * a * c - b * b) / (4 * a)))

# Напишите программу, которая выводит список хорошистов и отличников в классе. На вход программе
# подается натуральное число n, далее следует n строк с фамилией школьника и его оценкой на каждой из них.
# Программа должна вывести сначала все введённые строки с фамилиями и оценками учеников в том же порядке.
# Затем следует пустая строка, а затем выводятся строки с фамилиями и оценками хорошистов и отличников
# (в том же порядке). Оценка ученика – это натуральное число от 1 до 5. Гарантируется, что в классе есть
# хотя бы один хорошист (обладатель оценки 4) или отличник (получивший 5).
n = int(input())
num = []
for i in range(n):
    string = input()
    num.append(string)
print(*num, sep='\n')
print()
a = [tuple(string.split()) for string in num]  # tuple(string.split()) делит каждую строку ввода по пробелу,
# превращая 'Архипов 5'в кортеж 'Архипов', '5'.
num2 = []
for i in a:
    if i[1] in ('4', '5'):  # проверяет второй по индексу элемент кортежа
        num2.append(' '.join(i))  # склеивает кортеж обратно через пробел с добавлением в список
print(*num2, sep='\n')


students = [tuple(input().split()) for _ in range(int(input()))]
for student in students:
    print(*student)
print()
for name, grade in students:
    if int(grade) > 3:
        print(name, grade)


s = []
for i in range(int(input())):
    s.append(tuple(input().split()))
    print(*s[i])
print()
for m in s:
    if m[1] in '45':
        print(*m)


n = int(input())
pupil = tuple(input().split() for _ in range(n))
[print(*i) for i in pupil]
print()
[print(*i) for i in pupil if int(i[1]) > 3]


n = int(input())
s =[]
for i in range(n):
    s += [input().split()]
for c in s:
    print(*c)
print()
for c in s:
    if c[1] in '45':
        print(*c)


txt = 'BeeGeek'
lst = ['red', 'green', 'blue', 'cyan']
tpl1 = (*txt,)
tpl2 = (*lst,)
print(f'tpl1 = {tpl1}')
print(f'tpl2 = {tpl2}')
# на выводе:
# tpl1 = ('B', 'e', 'e', 'G', 'e', 'e', 'k')
# tpl2 = ('red', 'green', 'blue', 'cyan')


# Напишите программу, которая считывает натуральное число n и выводит первые n чисел последовательности
# Трибоначчи. На вход программе подается натуральное число n(n≤100) – количество членов последовательности.
# Программа должна вывести члены последовательности Трибоначчи, отделенные символом пробела.
# Последовательность Трибоначчи – последовательность натуральных чисел, где каждое последующее число
# является суммой трех предыдущих.
n = int(input())
f1, f2, f3 = 1, 1, 1
for i in range(n):
    print(f1, end=' ')
    f1, f2, f3 = f2, f3, f1 + f2 + f3  # число f1 принимает значение f2, число f2 принимает значение f3,
    # число f3 принимает значение f1 + f2 + f3. Каждый раз печатаем новое значение f1, по количеству
    # заданных символов Трибоначчи в последовательности range.


n = int(input())
t1 = t2 = t3 = 1
for _ in range(n):
    print(t1, end=' ')
    t1, t2, t3 = t2, t3, t1 + t2 + t3


n = int(input())
lst = [1, 1, 1]
for i in range(n-3):
    lst.append(sum(lst[-3:]))
print(*lst[:n])


n = int(input())
f1, f2, f3 = 1, 1, 1
if n == 1:
    print(f1)
elif n == 2:
    print(f1, f2, sep=' ')
elif n > 2:
    print(f1, f2, end=' ')
    for i in range(n - 2):
        print(f3, end=' ')
        f1, f2, f3 = f2, f3, f1 + f2 + f3


def dofigacci(n, lensum):
    ntuple = (1,) * lensum
    for _ in range(min(lensum, n)):
        print(1, end=' ')
    for _ in range(n - lensum):
        ntuple = *ntuple[1:], sum(ntuple)
        print(ntuple[-1], end=' ')
n = int(input())
dofigacci(n, 3)


tt = (1, 1, 1)
n = int(input())
for i in range(3, n):
  tt += (sum(tt[i-3:i]),)
print(*tt[:n])
