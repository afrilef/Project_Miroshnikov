# Вариант 17
# Дана строка. Преобразовать в ней все строчные буквы (как латинские, так и русские)
# в прописные.

tekst = input("Введите строку: ")
while not type(tekst) == str:   # проверка типа
    try:
        tekst = str(tekst)
    except ValueError: #при ошибке
        print('Ошибка, введите строку! ')
        M = input('Введите строку: ')

resultat = tekst.upper() #преобразует строчные буквы в прописные
print(resultat)