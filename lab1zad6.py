def znajdz_min_max(macierz):
    mini = macierz[0][0]
    maxi = macierz[0][0]
    pos_min = (0, 0)
    pos_max = (0, 0)

    for i in range(len(macierz)):
        for j in range(len(macierz[i])):
            if macierz[i][j] < mini:
                mini = macierz[i][j]
                pos_min = (i, j)
            if macierz[i][j] > maxi:
                maxi = macierz[i][j]
                pos_max = (i, j)

    print("Najmniejsza:", mini, "Indeks:", pos_min)
    print("Najwieksza:", maxi, "Indeks:", pos_max)
    print("\nMacierz:")

    for i in range(len(macierz)):
        wiersz = ""
        for j in range(len(macierz[i])):
            val = macierz[i][j]
            if (i, j) == pos_min:
                wiersz += "MIN "
            elif (i, j) == pos_max:
                wiersz += "MAX "
            else:
                wiersz += str(val) + " "
        print(wiersz)

macierz = [
    [5, 2, 9, 8],
    [1, 7, 3, 4],
    [6, 0, 2, 5]
]

znajdz_min_max(macierz)