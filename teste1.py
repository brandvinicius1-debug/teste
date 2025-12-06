print("=== Calculadora Simples ===")

# 1. Pegando os números do usuário
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

# 2. Escolher operação
print("Escolha a operação:")
print(" +  para somar")
print(" -  para subtrair")
print(" *  para multiplicar")
print(" /  para dividir")

op = input("Operação: ")

# 3. Fazendo o cálculo
if op == "+":
    resultado = num1 + num2
elif op == "-":
    resultado = num1 - num2
elif op == "*":
    resultado = num1 * num2
elif op == "/":
    if num2 == 0:
        resultado = "Erro: divisão por zero"
    else:
        resultado = num1 / num2
else:
    resultado = "Operação inválida!"

# 4. Mostrando o resultado
print("Resultado:", resultado)
