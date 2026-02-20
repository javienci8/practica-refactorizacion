def calcular_operacion(tipo_operacion, numero1, numero2):
    resultado = 0
    if tipo_operacion == 1:
        resultado = numero1 + numero2
        print("Resultado:", resultado)
    else:
        if tipo_operacion == 2:
            resultado = numero1 - numero2
            print("Resultado:", resultado)
        else:
            if tipo_operacion == 3:
                resultado = numero1 * numero2
                print("Resultado:", resultado)
            else:
                if tipo_operacion == 4:
                    if numero2 != 0:
                        resultado = numero1 / numero2
                        print("Resultado:", resultado)
                    else:
                        print("No se puede dividir por cero")
                else:
                    print("Operacion no valida")

x = 1
y = 10
z = 5
calcular_operacion(x, y, z)