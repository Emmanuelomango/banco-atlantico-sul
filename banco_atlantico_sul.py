saldo = 0
import os
import sys
def registro():
    #menu
    while True:
        limpar_tela()
        print ("<====================================>")
        print("Bem-Vindo ao Banco Atlântico Sul!")
        print("<====================================>")
        print("Por favor, escolha uma opção:")
        print("[1] Registrar    [2]Login    [3] Sair")
        escolha_registro = input ("Escolha: ").strip()
        if escolha_registro == "1":
            limpar_tela()
            print ("<====================================>")
            print("Registro - Banco Atlântico Sul!")
            print("<====================================>")
            nome_registro = input ("Nome de usuário: ").strip()
            senha_registro = input ("Senha: ").strip()
            confirmacao_senha = input ("digite a senha novamente: ").strip()
            saldo = 0 
        #verificação de senha
            while senha_registro != confirmacao_senha:
                print ("As senhas não correspondem. Tente novamente")
                senha_registro = input ("Senha: ").strip()
                confirmacao_senha = input ("digite a senha novamente: ").strip()
        #escrever arquivo
            with open ("dados_registro_guardar_sb.txt", "a") as dados_registro:
                dados_registro.write(f"{nome_registro},{senha_registro},{saldo}\n")
            print ("Usário registrado com sucesso!")
            continue  
        elif escolha_registro == "2":
            limpar_tela()
            print ("<====================================>")
            print("Login - Banco Atlântico Sul!")
            print("<====================================>")
            login_usuario = input("Usuário: ").strip()
            login_senha = input("Senha: ").strip()
            with open ("dados_registro_guardar_sb.txt", "r") as dados_registro:
                for linha in dados_registro: 
                    nome,senha,saldo = linha.strip().split(",")
                    if login_senha == senha and login_usuario == nome:      
                        print ("Seja Bem-Vindo!")
                        voltar_menu()
                        break
                else:
                    print ("Usuário não cadastro, por favor se registre.")
                    voltar_menu()
                    continue
        elif escolha_registro == "3":
            sys.exit()
        if login_senha == senha and login_usuario == nome:
            break
def saque():
    #menu saque
    global saldo
    limpar_tela()
    print("--------------------------------------")
    print(nome_usuario, "Quanto deseja sacar?")
    print("--------------------------------------")
    print("Insira um valor.") 
    while True:
        try:
            valor_saque = int(input("Digite o valor desejado: "))
            break
        except:
            print ("Apenas numeros, por favor!")
    #loop se numero for maior que o saldo
    while valor_saque > saldo or valor_saque <= 0:
        print ("Digite uma quantia válida.")
        while True:
            try:
                valor_saque = int(input("Digite o valor desejado: "))
                break
            except:
                print ("Insira apenas numeros")   
    #confirmação saque
    print ("Deseja continuar com o saque?")
    fechar_saque = input ("[Y/N]: ").strip().lower()
    while fechar_saque not in ("y", "n"):
        print("Digite uma opção válida.")
        fechar_saque = input("[Y/N]: ").lower().strip()
    if fechar_saque == ("n"):
        print ("Saque bloqueado.")
        print ("Deseja voltar ao menu [Y/N]?")
        yn_saque = input("[Y/N]: ").lower().strip()
        while yn_saque not in ("y", "n"):
            print("Digite uma opção válida.")
            yn_saque = input("[Y/N]: ").lower().strip()
        if yn_saque == "n":
            print ("Volte sempre!")
            sys.exit()
    #senha
    elif fechar_saque == "y":
        print ("Digite sua senha de login, por favor. (Você tem 3 tentativas para acerta-la.)")
        print ("O sistema voltará pro menu inicial por segurança do usuário.")
        tentativa_saque = 1 
        while tentativa_saque <= 3:
            print (f"Tentativa {tentativa_saque}/3")
            senha_saque = input ("Digite sua senha: ")
            if senha_saque == senha_usuario:
                saldo -= valor_saque
                limpar_tela()
                print("--------------------------------------")
                print (nome_usuario, " Sacou: R$ ", valor_saque)
                print ("Seu saldo atual é de: R$ ", saldo)
                print("--------------------------------------")
                voltar_menu()
                return
            else: 
                print ("Senha incorreta.")
                tentativa_saque += 1
        #bloqueio
        if tentativa_saque >= 3:
            print("Saque bloqueado.")
            voltar_menu()
            return
def deposito():
    #menu depósito
    global saldo
    limpar_tela()
    print("......................................")
    print(nome_usuario, "Quanto deseja depositar?")
    print("......................................")
    print("Insira um valor.")
    while True: 
        try:    
            valor_deposito = int(input("Digite o valor desejado: "))
            break
        except:
            print ("Apenas numeros, por favor!")
    #loop se caso o valor do deposito for negativo
    while valor_deposito <= 0:
        print ("Digite um valor válido.")
        while True:
            try: 
                valor_deposito = int(input("Digite o valor desejado: "))
                break
            except:
                print("Insira apenas numeros.")
    #confirmação depósito
    print ("Deseja confirmar o depósito?")
    fechar_deposito = input("[Y/N]: ").lower().strip()
    while fechar_deposito not in ("y", "n"):
        print("Digite uma opção válida.")
        fechar_deposito = input("[Y/N]: ").lower().strip()
    if fechar_deposito == "n":
        print ("Depósito bloqueado.")
        print ("Deseja voltar ao menu [Y/N]?")
        yn_deposito = input("[Y/N]: ").lower().strip()
        while yn_deposito not in ("y", "n"):
            print("Digite uma opção válida.")
            yn_deposito = input("[Y/N]: ").lower().strip()
        if yn_deposito == "n":
            print ("Volte sempre!")
            sys.exit()
        if yn_deposito == "y":
            return
    #senha
    elif fechar_deposito == "y":
        print ("Digite sua senha de login, por favor. (Você tem 3 tentativas para acerta-la.)")
        print ("O sistema voltará pro menu inicial por segurança do usuário.")
        tentativa_senha = 1
        while tentativa_senha <= 3:
            print (f"Tentativa {tentativa_senha}/3")
            senha_confirmacao = input ("Senha: ").strip()
            if senha_confirmacao == senha_usuario:
                saldo += valor_deposito
                print ("Senha correta")
                limpar_tela()
                print("====================================")
                print("Você depositou: R$", valor_deposito, ".")
                print ("Seu saldo atual é de: R$", saldo)
                print("====================================")
                voltar_menu()
                return
            else:
                print ("Senha incorreta.")
                tentativa_senha += 1
    #bloqueio
    print ("Deposito bloqueado.")
    voltar_menu()
    return
def voltar_menu():
    input ("Digite qualquer caracter para voltar. ")
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')
#registro
registro()
# menu login
while True:
    print("<====================================>")
    print("Bem-Vindo ao Banco Atlântico Sul!")
    print("<====================================>")
    print("Por favor, insira seu login e senha.")
    nome_usuario = input("Login: ")
    senha_usuario = input("Senha: ").strip()
    print("Deseja acessar essa conta? ")
    entrar_conta = input("[Y/N]: ").lower().strip()
    while entrar_conta not in ("y", "n"):
        print("selecione uma opção válida!")
        print("Deseja acessar sua conta?")
        entrar_conta = input("[Y/N]: ").lower().strip()
    if entrar_conta == "n":
        print("Deseja fechar o programa?")
        fechar_programa = input("[Y/N]: ").lower().strip()
        while fechar_programa not in ("y", "n"):
            print("Digite uma opção válida.")
            print("Deseja fechar o programa?")
            fechar_programa = input("[Y/N]: ").lower().strip()
        if fechar_programa == "y":
            break
        if fechar_programa == "n":
            limpar_tela()
            continue
# menu principal
    while True:
        limpar_tela()
        print("Olá! Seja Bem-Vindo ", nome_usuario, "!")
        print("......................................")
        print("Qual serviço realizar fazer?")
        print("[1] Ver Saldo", "[2] Depositar", "[3] Sacar", "[4] Sair")
        escolha_menu = (input("Escolha: "))
        while escolha_menu not in ("1", "2", "3", "4"):
            print("selecione uma opção válida!")
            print("Qual serviço realizar fazer?")
            print("[1] Ver Saldo", "[2] Depositar", "[3] Sacar", "[4] Sair")
            escolha_menu = (input("Escolha: "))
        #saldo
        if escolha_menu == ("1"):
            limpar_tela()
            print("......................................")
            print(nome_usuario, "Seu saldo disponível é: ", saldo)
            print("......................................")
            print("Escolha uma opção.")
            print("[1] Sacar", "[2] Depositar", "[3] Sair")
            escolha_saldo = input ("Selecione uma opção: ").strip()
            while escolha_saldo not in ("1", "2", "3"):
                print ("Digite alguma opção válida.")
                escolha_saldo = input ("Selecione uma opção: ").strip()
            if escolha_saldo == ("1"):
                saque ()
            elif escolha_saldo == ("2"):
                deposito()
        #deposito
        elif escolha_menu == ("2"):
            deposito()
        #saque
        elif escolha_menu == ("3"):
            saque()            
        elif escolha_menu == ("4"):
            print ("Obrigado pela preferencia!")
            sys.exit()