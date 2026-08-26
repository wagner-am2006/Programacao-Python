faturamento = float(input("Informe o faturamento da empresa: R$"))
custo = float(input("Informe o custo da produção: R$"))
lucro = (faturamento-custo)
lucro = faturamento - custo
lucro = f"R$ {lucro :_.2f}"
lucro = lucro.replace('.', ',').replace('_', '.')
print("O lucro da empresa é: R$", lucro)