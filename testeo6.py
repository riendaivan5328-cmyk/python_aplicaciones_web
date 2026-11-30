palabra = str(input('Dame una palabra:').lower())
largura = len(palabra)
i = 0
palindroma = False

for letra in palabra:
    if letra != palabra[largura - 1 - i]:
        print("Esta palabra no es palindroma")
        break
    else: palindroma = True
    i = i + 1

if palindroma:
    print("Esta palabra es palindroma")