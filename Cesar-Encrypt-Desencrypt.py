ALFABETO_MAYUS = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZÁÉÍÓÚÜ"
ALFABETO_MINUS = "abcdefghijklmnñopqrstuvwxyzáéíóúü"


def desplazar_caracter(caracter, clave):
    if caracter in ALFABETO_MAYUS:
        alfabeto = ALFABETO_MAYUS
    elif caracter in ALFABETO_MINUS:
        alfabeto = ALFABETO_MINUS
    else:
        return caracter

    posicion = alfabeto.index(caracter)
    nueva_posicion = (posicion + clave) % len(alfabeto)

    return alfabeto[nueva_posicion]


def cifrar_cesar(texto, clave):
    resultado = ""

    for caracter in texto:
        resultado += desplazar_caracter(caracter, clave)

    return resultado


def descifrar_cesar(texto, clave):
    return cifrar_cesar(texto, -clave)


def fuerza_bruta_cesar(texto):
    cantidad_letras = len(ALFABETO_MAYUS)

    for clave in range(cantidad_letras):
        posible_mensaje = descifrar_cesar(texto, clave)
        print("Clave", clave, ":", posible_mensaje)


mensaje = input("Escribe el mensaje: ")
clave = int(input("Escribe la clave de desplazamiento: "))

mensaje_cifrado = cifrar_cesar(mensaje, clave)
mensaje_descifrado = descifrar_cesar(mensaje_cifrado, clave)

print("\nMensaje original:", mensaje)
print("Mensaje cifrado:", mensaje_cifrado)
print("Mensaje descifrado:", mensaje_descifrado)

print("\nAtaque por fuerza bruta:")
fuerza_bruta_cesar(mensaje_cifrado)
