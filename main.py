def tugilgan_yil():
    ism = input("Ismingiz: ")
    yosh = int(input("Yoshingiz: "))
    print(ism, 2026 - yosh, "yilda tug'ilgan")

tugilgan_yil()


def kvadrat_kub():
    son = int(input("Son kiriting: "))
    print("Kvadrati:", son ** 2)
    print("Kubi:", son ** 3)

kvadrat_kub()


def juft_toq():
    son = int(input("Son kiriting: "))

    if son % 2 == 0:
        print("Juft son")
    else:
        print("Toq son")

juft_toq()


def katta_son():
    a = int(input("1-son: "))
    b = int(input("2-son: "))

    if a > b:
        print(a)
    elif b > a:
        print(b)
    else:
        print("Sonlar teng")

katta_son()


def daraja(x, y):
    print(x ** y)

x = int(input("x = "))
y = int(input("y = "))
daraja(x, y)


def daraja2(x, y=2):
    print(x ** y)

x = int(input("x = "))
daraja2(x)


def bolinish_alomatlari(son):
    for i in range(2, 11):
        if son % i == 0:
            print(son, i, "ga qoldiqsiz bo'linadi")

son = int(input("Son kiriting: "))
bolinish_alomatlari(son)