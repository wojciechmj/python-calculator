try:
    a = float(input("Podaj pierwszą liczbę: "))
    b = float(input("Podaj drugą liczbę: "))
    znak = input("Wybierz działanie (+, -, *, /): ")

    if znak == "+":
        print("Wynik:", a + b)

    elif znak == "-":
        print("Wynik:", a - b)

    elif znak == "*":
        print("Wynik:", a * b)

    elif znak == "/":
        if b == 0:
            print("Błąd: nie można dzielić przez zero!")
        else:
            print("Wynik:", a / b)

    else:
        print("Błąd: nieznane działanie!")

except ValueError:
    print("Błąd: wpisz poprawne liczby!")
