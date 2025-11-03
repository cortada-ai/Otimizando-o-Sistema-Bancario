def depositar(saldo, deposito, extrato):
    if deposito > 0:
        saldo += deposito
        extrato += f"Valor depositado: R$ {deposito:.2f}\n"
    else:
        print("\nNão foi possível realizar a operação. Deposite um valor maior que 0")
    return saldo, extrato

def sacar(saldo, saque, extrato):
    if saque <= saldo:
        saldo -= saque
        extrato += f"Valor sacado: R$ {saque:.2f}\n"
    else:
        print("\nsaldo insuficiente")
    return saldo, extrato

def validar_cpf(cpf: str) -> bool:
    cpf = ''.join(filter(str.isdigit, cpf))

    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False

    soma1 = sum(int(cpf[i]) * (10 - i) for i in range(9))
    digito1 = (soma1 * 10 % 11) % 10

    soma2 = sum(int(cpf[i]) * (11 - i) for i in range(10))
    digito2 = (soma2 * 10 % 11) % 10

    return cpf[-2:] == f"{digito1}{digito2}"

from datetime import datetime

def validar_data(data):
    try:
        datetime.strptime(data, "%d/%m/%Y")
        return True
    except ValueError:
        return False

def cadastrar_cliente():
    print("\n=== Cadastro de Cliente ===")
    nome = input("Nome completo: ")
    cpf = input("CPF (11 dígitos): ")
    cpf = ''.join(filter(str.isdigit, cpf))

    if not validar_cpf(cpf):
        print("CPF inválido. Deve conter 11 dígitos numéricos.")
        return

    for cliente in clientes:
        
        if cliente["cpf"] == cpf:
            print("Este CPF já está cadastrado.")
            return

    nascimento = input("Data de nascimento (DD/MM/AAAA): ")
    if not validar_data(nascimento):
        print("Data de nascimento inválida. Use o formato DD/MM/AAAA.")
        return

    endereco = input("Endereço completo: ")

    cliente = {
        "nome": nome,
        "cpf": cpf,
        "nascimento": nascimento,
        "endereco": endereco
    }

    clientes.append(cliente)
    print("\nCliente cadastrado com sucesso!")
    return clientes

def listar_clientes():
    print("\n=== Lista de Clientes Cadastrados ===")
    if not clientes:
        print("Nenhum cliente cadastrado.")
    else:
        for i, cliente in enumerate(clientes, start=1):
            print(f"\nCliente {i}:")
            print(f"Nome: {cliente['nome']}")
            print(f"CPF: {cliente['cpf']}")
            print(f"Nascimento: {cliente['nascimento']}")
            print(f"Endereço: {cliente['endereco']}")



def cadastrar_conta(agencia, numero_conta, clientes):
    cpf = input(("Informe o CPF do cliente: "))
    cpf = ''.join(filter(str.isdigit, cpf))
    
    for cliente in clientes:
        if cliente["cpf"] == cpf:
            print("\n=== Conta criada com sucesso! ===")
            return {"agencia": agencia, "numero_conta": numero_conta, "cliente": cliente}

    else:
        print("Este CPF não está cadastrado.")

def listar_contas(contas):
    print("\n=== Relatório de Contas Criadas ===")
    if not contas:
        print("Nenhuma conta cadastrada.")
    else:
        for i, conta in enumerate(contas, start=1):
            print(f"\nConta {i}:")
            print(f"Agência: {conta['agencia']}")
            print(f"Número da Conta: {conta['numero_conta']}")
            print(f"Titular: {conta['cliente']['nome']}")
            print(f"CPF: {conta['cliente']['cpf']}")


def exibir_extrato(saldo, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo:\t\tR$ {saldo:.2f}")
    print("==========================================")

def menu():
    menu = """\n
    ================ MENU ================
    [1]\tDepositar
    [2]\tSacar
    [3]\tCadastrar novo cliente
    [4]\tCadastrar nova conta
    [5]
    [6]
    [7]\tRelatório de contas
    [8]\tRelatório de clientes cadastrados
    [9]\tExtrato
    [0]\tSair
    => """
    return input(menu)
    
saldo = 0
extrato = ""
clientes = []
AGENCIA = "0001"
contas = []

while True:
        opcao = menu()

        if opcao == "1":

            deposito = float(input("Digite o valor a ser depositado: R$ "))
            saldo, extrato = depositar(saldo, deposito, extrato)
            print ("\nDepósito efetuado com sucesso !!")
            print(f"Novo saldo: R$ {saldo:.2f}")
        
        elif opcao == "2":

            saque = float(input("Digite o valor a ser sacado: R$ "))
            saldo, extrato = sacar(saldo, saque, extrato)
            print ("\nSaque efetuado com sucesso !!")
            print(f"Novo saldo: R$ {saldo:.2f}")

        elif opcao == "3":
            clientes = cadastrar_cliente()

        elif opcao == "4":
            numero_conta = len(contas) + 1
            conta = cadastrar_conta(AGENCIA, numero_conta, clientes)

            if conta:
                contas.append(conta)

        elif opcao == "7":
             listar_contas(contas)
        
        elif opcao == "8":
            listar_clientes()

        elif opcao == "9":
            exibir_extrato(saldo, extrato)

        elif opcao =="0":
            break
        else:
            print("\nOperação inválida, selecione a operação desejada")

