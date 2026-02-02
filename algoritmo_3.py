while True:
    try:
        # Solicita um número inteiro ao usuário
        n = int(input("Digite um número inteiro: "))
        
        # Verifica se o número é zero
        if n == 0:
            print("Número não pode ser zero. Tente novamente.")
            continue  # Volta para o início do loop
        
        # Imprime o resultado formatado
        print(f"O número é {n}")
        break  # Sai do loop
        
    except ValueError:
        print("Erro: Por favor, digite um número inteiro válido.")