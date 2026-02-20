def calc(a, b, c):
    r = 0
    if a == 1:
        r = b + c
        print("Resultado:", r)
    else:
        if a == 2:
            r = b - c
            print("Resultado:", r)
        else:
            if a == 3:
                r = b * c
                print("Resultado:", r)
            else:
                if a == 4:
                    if c != 0:
                        r = b / c
                        print("Resultado:", r)
                    else:
                        print("No se puede dividir por cero")
                else:
                    print("Operacion no valida")

x = 1
y = 10
z = 5
calc(x, y, z)