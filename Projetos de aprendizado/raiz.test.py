import math
numero = float(input("Digite um número qualquer: "))
if numero > 0:
    r = math.sqrt (numero)
    print("A raíz quadrada do número", numero, "é", r)
else:
    print("Número negativo não tem raíz")
