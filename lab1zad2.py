n = int(input("Ile liczb w ciagu: "))
ile_parzystych = 0

for i in range(n):
    liczba = int(input("Podaj liczbe: "))
    if liczba % 2 == 0:
        ile_parzystych = ile_parzystych + 1

print("Liczba parzystych:", ile_parzystych)