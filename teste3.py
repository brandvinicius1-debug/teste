print("=== Sistema de Login Simples ===\n")

# Dicionário onde guardaremos usuários e senhas
usuarios = {}  # exemplo: {"vinicius": "1234"}

while True:
    print("\nMenu:")
    print("1 - Cadastrar usuário")
    print("2 - Fazer login")
    print("3 - Listar usuários")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    # CADASTRO
    if opcao == "1":
        nome = input("Digite um nome de usuário: ")
        
        if nome in usuarios:
            print("❌ Usuário já existe!")
        else:
            senha = input("Digite uma senha: ")
            usuarios[nome] = senha
            print("✅ Usuário cadastrado com sucesso!")

    # LOGIN
    elif opcao == "2":
        nome = input("Usuário: ")
        senha = input("Senha: ")

        if nome in usuarios and usuarios[nome] == senha:
            print("✅ Login realizado com sucesso!")
        else:
            print("❌ Usuário ou senha incorretos!")

    # LISTAGEM
    elif opcao == "3":
        if len(usuarios) == 0:
            print("Nenhum usuário cadastrado.")
        else:
            print("Usuários cadastrados:")
            for u in usuarios:
                print(" -", u)

    # SAIR
    elif opcao == "4":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")
