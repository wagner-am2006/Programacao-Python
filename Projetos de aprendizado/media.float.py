nome = (input("Digite seu nome: "))
n1 = float(input("Digite sua nota: "))
n2 = float(input("Digite sua segunda nota: "))
m = (n1 + n2)/2
if m >=6:
    print("Parabéns", nome, "você foi aprovado")
else:
    print(nome, "Infelizmente você foi reprovado")