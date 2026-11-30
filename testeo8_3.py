import sys
import testeo8_1users


def buscar_dato(valor):
    valor = valor.strip().lower()
    if "@" in valor:
        nombre = testeo8_1users.obtener_nombre(valor)
        if nombre != "correo no encontrado":
            print(f"El usuario del correo {valor} es: {nombre}")
        else:
            print(f"No se encontro ningun usuario con el correo: {valor}")
    else:
        correo = testeo8_1users.obtener_email(valor)
        if correo != "usuario no encontrado":
            print(f"El correo de {valor} es: {correo}")
        else:
            print(f"No se encuentra el correo de {valor}")


if len(sys.argv) > 1:
    buscar_dato(sys.argv[1])
else:
    while testeo8_1users.usuarios:
        entrada = input("Introduce un nombre o correo o salir): ").strip().lower()
        if entrada.lower() == "salir":
            break
        buscar_dato(entrada)