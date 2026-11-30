
jugador1punt= 0
jugador2punt= 0

while jugador1punt < 2 and jugador2punt < 2:
    jugador1 = input("Ingrese eleccion jugador1: ").lower()
    jugador2 = input("Ingrese eleccion jugador2: ").lower()


    if jugador1 not in ["piedra", "papel", "tijera"] or jugador2 not in ["piedra", "papel", "tijera"]:
        print("Asi no se juega chaval")
    else:
        if jugador1 == jugador2:
            print("Empate")
        elif (jugador1 == "piedra" and jugador2 == "tijera") or (jugador1 == "tijera" and jugador2 == "papel") or (jugador1 == "papel" and jugador2 == "piedra"):
            print("Jugador 1 gana")
            jugador1punt += 1
        else:
            print("Jugador 2 gana")
            jugador2punt += 1
    print("Puntaje jugador 1:", jugador1punt)
    print("Puntaje jugador 2:", jugador2punt)
    if jugador1punt == 2:
        print("Jugador 1 gana el juego")
    elif jugador2punt == 2:
        print("Jugador 2 gana el juego")

