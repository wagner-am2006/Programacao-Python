from random import *
senha = randint (1000, 9999)
while True:
    digitos = int(input("Digite sua senha de 4 digitos: "))
    
    if digitos == senha:
        print("Você acertou a senha!")
        break
    elif digitos < senha:
        print("A senha correta é maior")
    else:
        print("A senha correta é menor")

