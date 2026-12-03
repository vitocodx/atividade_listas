conta = 0
while True:
    print("=====Lanchonete=====")
    print("1. adicionar pedido")
    print("2. consultar total da conta")
    print("3. calcular desconto")
    print("4. encerrar o programa, se a conta exceder 100 reais desconto de 10%")

    opcao = int(input("Qual opção deseja escolher:"))

    if opcao == 1:
        pedido = float(input("Adicione o valor do pedido:"))
        conta += pedido
    if opcao == 2:
        print(f"Seu gasto até agora é:{conta}")
    
    if opcao == 3:
        if conta > 100:
            print(f"{conta - 0.10}")

        else:
            print("Ainda não há desconto")

    if opcao == 4:
        if conta > 100:
            print(f"Sua conta deu:{conta - (conta * 0.10)}")

        else:
            print(f"{conta}")
        
        break