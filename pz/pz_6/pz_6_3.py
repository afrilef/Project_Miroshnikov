# Вариант 17
# Дан список A размера N и целое число K (1 < K < 4, K < N ). Осуществить
# циклический сдвиг элементов списка влево на K позиций (при этом AN перейдет в
# AN_K, AN-1 — в AN-K-1, ..., A1 — в AN-K+1). Допускается использовать вспомогательный
# список из 4 элементов.

from random import*

N = input('Введите размер списка: ')
while not type(N) == int:   # проверка типа
    try:
        N = int(N)
    except ValueError:
        print('Ошибка, введите число! ')
        N = input('Введите число: ')

A = [randint(-25, 25) for i in range(N)]
print('Исходный список A:', A)

K = input('Введите величину среза K: ')
while type(K) != int or not (1 < K < 4 and K < N):
    try:
        K = int(K)
        if not (1 < K < 4 and K < N):
            print('Ошибка! K должно быть больше 1, меньше 4 и меньше N.')
            K = input('Введите K еще раз: ')
    except ValueError:
        print('Ошибка, введите целое число!')
        K = input('Введите K еще раз: ')

spisok_pomoshnik = [0] * 4
for i in range(K): # сохраняем K элементов в другой список
    spisok_pomoshnik[i] = A[i]
for i in range(K, N): # 'сдвигаем' список A на K позиций
    A[i - K] = A[i]
for i in range(K): # возвращаем элементы из другого списка в конец списка A
    A[N - K + i] = spisok_pomoshnik[i]

print('Список после сдвига:', A)