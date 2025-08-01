s_number = 7

number = int(input("Introduce un número: "))

while number != s_number:
    if number < s_number:
        print("El número es menor que el número secreto.")
    else:
        print("El número es mayor que el número secreto.")

    number = int(input("Introduce un número: "))

print("¡Felicidades! Has adivinado el número secreto.")