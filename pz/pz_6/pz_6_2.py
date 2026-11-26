# Вариант 17
# Дан список размера N. Найти номера двух ближайших элементов из этого списка (то
# есть элементов с наименьшим модулем разности) и вывести эти номера в порядке
# возрастания.

from random import*

while True:
    try:
        N = int(input('Введите размер списка: '))
        if N >= 2:
            break
        print('Ошибка! Введите число >= 2.')
    except ValueError:
        print('Ошибка, введите целое число!')

A = [randint(-50, 50) for i in range(N)]
print('Исходный список:', A)

min_raznitsa = abs(A[0] - A[1])
indx1 = 0
indx2 = 1

for i in range(N - 1):
    for j in range(i + 1, N):
        raznitsa = abs(A[i] - A[j])
        if raznitsa < min_raznitsa:
            min_raznitsa = raznitsa
            indx1 = i
            indx2 = j

print('индексы 2-ух ближайших элементов:', indx1 + 1, indx2 + 1)