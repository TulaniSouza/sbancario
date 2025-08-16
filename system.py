menu = """
[1] Depositar
[2] Sacar
[3] Extrato
[0] Sair
=> """

saldo = 0.0
limite= 500.00
extrato= ""
numero_saques = 0
LIMITE_SAQUES = 3

while True:
    opcao = input(menu)

    if opcao == "1":
        valor = float(input("Informe o valor do depósito: R$ "))

        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"
        else:
            print(" X Operação falhou! O valor informado é inválido")

    elif opcao == "2":
        valor = float(input("Informe o valor do saque: R$ "))
        
        if valor > saldo:
            print(" X Operação falhou! Saldo insuficiente")
        elif valor > LIMITE_SAQUES:
            print("X Operação falhou! Saldo insuficiente.")
        elif valor > LIMITE_SAQUES:
            print("X Operação falhou! O valor do saque excede o limite de R$ 500.00")
        elif numero_saques >= LIMITE_SAQUES:
            print("X Operação falhou! Limite diário de saques atingido.")
        elif valor > 0:
            saldo -= valor
            extrato += f"Saque: R$ {valor:.2f}\n"
            numero_saques += 1
            print(f"Saque de R$ {valor:.2f} realizado com sucesso!")
        else:
            print("Operação falhou! O valor informado é inválido.")

    elif opcao == "3":
        print("\n=== EXTRATO ===")
        if extrato == "":
            print("Não foram realizadas movimentações.")
        else:
            print(extrato, end="")
        print(f"\nSaldo atual R$ {saldo:.2f}")

    elif opcao == "0":
        print("Obrigado por usar nosso sistema bancário!")
        break
    else:
        print("X Opção inválida. Tente novamente a operação desejada.")
        
