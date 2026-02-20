def sumar(numero1, numero2):
    return numero1 + numero2


def restar(numero1, numero2):
    return numero1 - numero2


def multiplicar(numero1, numero2):
    return numero1 * numero2


def dividir(numero1, numero2):
    if numero2 != 0:
        return numero1 / numero2
    else:
        print("No se puede dividir por cero")
        return None


def calcular_operacion(tipo_operacion, numero1, numero2):
    if tipo_operacion == 1:
        resultado = sumar(numero1, numero2)
    elif tipo_operacion == 2:
        resultado = restar(numero1, numero2)
    elif tipo_operacion == 3:
        resultado = multiplicar(numero1, numero2)
    elif tipo_operacion == 4:
        resultado = dividir(numero1, numero2)
    else:
        print("Operacion no valida")
        return

    if resultado is not None:
        print("Resultado:", resultado)


x = 1
y = 10
z = 5
calcular_operacion(x, y, z)