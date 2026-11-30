import random

numero = random.randint(1, 9)
intentos = 0
ganado = False

print("El número a adivinar es: " + str(numero))

while not ganado:
    input_numero = input("Adivina el número (o escribe 'exit' para salir): ")

    if input_numero.lower() == "exit":
        print("¡Saliendo del juego!")
        print("Hiciste un total de " + str(intentos) + " intentos.")
        break

    if not input_numero.isdigit() or not (1 <= int(input_numero) <= 9):
        print("El número debe estar entre 1 y 9. Inténtalo de nuevo.")
    else:
        intentos += 1
        if int(input_numero) == numero:
            print("¡Felicidades! Adivinaste el número en " + str(intentos) + " intentos.")
            ganado = True
        else:
            print("Inténtalo de nuevo.")
