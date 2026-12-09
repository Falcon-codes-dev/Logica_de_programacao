vl = float(input("Digite um valor: "))
qtd = int(input("Digite a quantidade: "))
divisão = vl / qtd 
print(f"A divisão entre {vl} e {qtd: .2f} é: ")
print(f"Rsultado com 2f: {divisão: .2f}")
print(f"Resultados com round: {round(divisão,2)}")