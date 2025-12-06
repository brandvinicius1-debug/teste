import random
import string

print("=== Gerador de Senhas ===\n")

# 1. Tamanho da senha
tamanho = int(input("Digite o tamanho da senha: "))

# 2. Caracteres possíveis
caracteres = string.ascii_letters + string.digits + string.punctuation

# 3. Gerando a senha
senha = ''.join(random.choice(caracteres) for _ in range(tamanho))

# 4. Resultado
print("\nSenha gerada:")
print(senha)
