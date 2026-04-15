# Tayna Jimenes Silva
# RM569337


# Exercício 1

print("Exercício 1")

macas = int(input("Digite a quantidade de maçãs vendidas: "))
bananas = int(input("Digite a quantidade de bananas vendidas: "))

if macas > bananas:
    print("As maçãs venderam mais.")
elif bananas > macas:
    print("As bananas venderam mais.")
else:
    print("Houve empate nas vendas.")

print()



# Exercício 2

print("Exercício 2")

a = int(input("Digite os dias da atividade A: "))
b = int(input("Digite os dias da atividade B: "))
c = int(input("Digite os dias da atividade C: "))

if a < 0 or b < 0 or c < 0:
    print("Erro: valores inválidos (não podem ser negativos).")
else:
    total = a + b + c
    print(f"O tempo total do projeto é: {total} dias.")

print()



# Exercício 3

print("Exercício 3")

temperatura = float(input("Digite a temperatura da sala (°C): "))

if temperatura > 25:
    print("ALERTA: Temperatura acima do limite!")
else:
    print("Temperatura dentro do limite seguro.")

print()



# Exercício 4

print("Exercício 4")

peso = float(input("Digite o peso (kg): "))
altura = float(input("Digite a altura (m): "))

imc = peso / (altura ** 2)

print(f"IMC: {imc:.2f}")

if imc < 18.5:
    print("Classificação: Abaixo do peso")
elif imc < 25:
    print("Classificação: Peso normal")
else:
    print("Classificação: Acima do peso")

print()



# Exercício 5

print("Exercício 5")

limite = 3000
despesas = float(input("Digite o total de despesas (R$): "))

if despesas > limite:
    print("Você ultrapassou o limite do orçamento!")
else:
    print("Você ainda está dentro do orçamento.")