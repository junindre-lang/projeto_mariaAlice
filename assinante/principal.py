from assinante.assi import Assinante
from assinante.filme import Filme


Assinantes = []
Filmes = []


def admin():

    while True:
        if adme == "malina@gmail.com" and adms == "m1a4":
            print("--- Funções ---")
            print("10 - Cadastrar filme.")
            print("20 - Listar Assinantes.")
            print("00 - Voltar.")
            op = int(input("Digite sua escolha: "))

            if op == 10:
                nf = input("Digite o nome do filme: ")
                pf = input("Digite o plano do filme: ")
                gf = input("Digite o gênero do filme: ")
                movie = Filme(nf, pf, gf)
                Filmes.append(movie)
                print("Filme adicionado!")

            elif op == 20:
                for assinant in Assinantes:
                    print("O email do assinante é: ", assinant.email)
            else:
                break


op = 9999
while op != 0:
    print("\n--- Tela Inicial ---")
    print("1 - Criar conta.")
    print("2 - Fazer login.")
    print("3 - Entrar como ADM.")
    print("0 - Sair.")
    op = int(input("Digite sua escolha: "))

    if op == 1:
        print("\n--- Catálogo de Planos ---")
        print("- Plano Basic: 100,00.")
        print("- Plano Standard: 200,00.")
        print("- Plano Premium: 350,00.")
        print("- Sair.")
        n = input("Digite seu nome: ")
        e = input("Digite seu email: ")
        senha1 = input("Digite sua senha (Letras&Números!): ")
        s = input("Confirme sua senha: ")
        while s != senha1:
            s = input(("Senha incorreta, digite novamente: "))
        p = input("Digite seu plano: ")
        if p == "Basic":
            forma = input("Você deseja pagar no Pix ou Cartão? ")
            pagar = int(input("Digite o valor: "))
            while pagar != 100:
                pagar = int(input("Digite o valor correto: "))
            newassi = Assinante(n, e, s, p)
            Assinantes.append(newassi)
            print("Conta criada!")
        elif p == "Standard":
            way = input("Você deseja pagar no Pix ou Cartão? ")
            pay = int(input("Digite o valor: "))
            while pay != 200:
                pay = int(input("Digite o valor correto: "))
            newassi = Assinante(n, e, s, p)
            Assinantes.append(newassi)
            print("Conta criada!")
        elif p == "Premium":
            wy = input("Você deseja pagar no Pix ou Cartão? ")
            py = int(input("Digite o valor: "))
            while py != 350:
                py = int(input("Digite o valor correto: "))
            newassi = Assinante(n, e, s, p)
            Assinantes.append(newassi)
            print("Conta criada!")

    elif op == 2:
        ema = input("Digite seu email: ")
        sen = input("Digite sua senha (Letras&Números!): ")
        logado = None
        for i in range(len(Assinantes)):
            if ema == Assinantes[i].email and sen == Assinantes[i].senha:
                logado = Assinantes[i]
                break

        if logado:
            print("Login feito!")
            op = 9999
            while op != 10:
                print("\n--- Bem-Vindo(a)!! ---")
                print("11 - Assistir Filme.")
                print("12 - Mudar de plano.")
                print("13 - Histórico de filmes.")
                print("10 - Voltar.\n")
                op = int(input("Digite sua escolha: "))

                if op == 11:
                    print("\n-- FILMES --")
                    for movie in Filmes:
                        print("\n> ", movie.nome_filme,": ", movie.plano_filme)
                    nome_filme = input("Qual filme deseja assistir? ")
                    plano_filme = input("Qual o plano dele? ")
                    logado.ver_filme(nome_filme, plano_filme)

                elif op == 12:
                    logado.incluir()
                    plano = input("Para qual plano deseja mudar? ")
                    logado.mudar_plano(plano)
                    print("Plano atualizado!")

                elif op == 13:
                    print("\n*-* Histórico de filmes -")
                    logado.listar_historico()
        else:
            print("Email ou senha inválidos.")

    elif op == 3:
        adme = input("Digite o email: ")
        adms = input("Digite a senha: ")
        admin()