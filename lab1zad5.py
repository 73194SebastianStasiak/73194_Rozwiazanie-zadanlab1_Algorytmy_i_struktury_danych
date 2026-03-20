def druga_najwieksza(lista):
    unikalne = list(set(lista))
    unikalne.sort()
    return unikalne[-2]

lista1 = [10, 20, 4, 45, 99, 99]
print(druga_najwieksza(lista1))

lista2 = [1, 2, 3, 4, 5]
print(druga_najwieksza(lista2))

lista3 = [10, 10, 10, 9]
print(druga_najwieksza(lista3))