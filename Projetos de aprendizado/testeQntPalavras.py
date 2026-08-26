texto = input("Digite um texto: ")
pontuação = [".", ",", "!", "-", ":", ";", "?"]
for p in pontuação:
    textoreal = texto.replace(p, " ")
qntpalavras = len(textoreal.split())
print("A qunatidade de palavras é: ", qntpalavras)
