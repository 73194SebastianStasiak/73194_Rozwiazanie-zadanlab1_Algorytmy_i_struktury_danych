import random

losowa = random.randint(1, 100)
proby = 1

while True:
    strzal = int(input("Podaj liczbe: "))

    if strzal == losowa:
        break
    elif strzal > losowa:
        print("Liczba jest wieksza")
    else:
        print("Liczba jest mniejsza")

    proby = proby + 1

print("Poprawna liczba to:", losowa)
print("Ilosc prob:", proby)