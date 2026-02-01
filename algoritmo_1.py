while True:
    try:
        # Solicita um número inteiro ao usuário
        n = int(input("Digite um número inteiro: "))
        
        # Imprime o resultado formatado
        print(f"O número é {n}")
        break
    except ValueError:
        print("Erro: Por favor, digite um número inteiro válido.")