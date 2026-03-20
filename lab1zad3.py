n = int(input("Podaj ilosc elementow: "))
ciag = []

for i in range(n):
    liczba = int(input("Podaj liczbe do ciagu: "))
    ciag.append(liczba)

szukana = int(input("Podaj liczbe do znalezienia: "))

if szukana in ciag:
    indeks = ciag.index(szukana)
    print("Liczba wystepuje w ciagu.")
    print("Indeks pierwszego wystapienia:", indeks)
else:
    print("Liczby nie ma w ciagu.")