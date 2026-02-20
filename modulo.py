def sumar(numero1, numero2):
    """
    Suma dos números y devuelve el resultado.

    :param numero1: Primer número a sumar
    :param numero2: Segundo número a sumar
    :return: Resultado de la suma
    """
    return numero1 + numero2


def restar(numero1, numero2):
    """
    Resta el segundo número al primero.

    :param numero1: Primer número
    :param numero2: Segundo número
    :return: Resultado de la resta
    """
    return numero1 - numero2


def multiplicar(numero1, numero2):
    """
    Multiplica dos números.

    :param numero1: Primer número
    :param numero2: Segundo número
    :return: Resultado de la multiplicación
    """
    return numero1 * numero2


def dividir(numero1, numero2):
    """
    Divide dos números si el divisor no es cero.

    :param numero1: Dividendo
    :param numero2: Divisor
    :return: Resultado de la división o None si no es posible
    """
    if numero2 != 0:
        return numero1 / numero2
    else:
        # Control de error para evitar división por cero
        print("No se puede dividir por cero")
        return None


def calcular_operacion(tipo_operacion, numero1, numero2):
    """
    Realiza una operación matemática según el tipo indicado.

    :param tipo_operacion: 1=suma, 2=resta, 3=multiplicación, 4=división
    :param numero1: Primer operando
    :param numero2: Segundo operando
    :return: None (muestra el resultado por pantalla)
    """

    # Selección de la operación según el código recibido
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

    # Mostrar resultado solo si la operación fue válida
    if resultado is not None:
        print("Resultado:", resultado)


# Valores de prueba
x = 1
y = 10
z = 5

# Llamada principal al programa
calcular_operacion(x, y, z)