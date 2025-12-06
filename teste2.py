print("=== Conversor de Moedas ===")

# Valores fixos (você pode mudar depois)
cotacao_dolar = 5.65
cotacao_euro = 6.18
cotacao_libra = 7.10

# 1. Valor em reais
valor = float(input("Digite o valor em reais (R$): "))

# 2. Menu de moedas
print("\nConverter para:")
print("1 - Dólar (USD)")
print("2 - Euro (EUR)")
print("3 - Libra (GBP)")

op = input("Escolha a opção: ")

# 3. Conversão
if op == "1":
    convertido = valor / cotacao_dolar
    moeda = "USD"
elif op == "2":
    convertido = valor / cotacao_euro
    moeda = "EUR"
elif op == "3":
    convertido = valor / cotacao_libra
    moeda = "GBP"
else:
    convertido = None

# 4. Resultado
if convertido is not None:
    print(f"\nR${valor:.2f} equivalem a {convertido:.2f} {moeda}")
else:
    print("\nOpção inválida!")
