from assinante.pessoa import Pessoa

class Assinante(Pessoa):
    def _init_(self, nome, email, senha, plano):
        super()._init_(nome, email, senha)
        self.__historico = []
        self.lista_planos = ["Basic", "Standard", "Premium"]
        if plano in self.lista_planos:
            self.plano = plano
        else:
            plano = input("Plano não existente. Digite o plano novamente: ")


    def mudar_plano(self, novoplano):
        if novoplano in self.lista_planos:
            self.plano = novoplano
        else:
            novoplano = input("Plano não existente. Digite o plano novamente: ")


    def ver_filme(self, nome_filme, plano_filme):
        if self.plano == plano_filme:
            print("Pode assistir o filme: ", nome_filme)
            self.__historico.append(nome_filme)
        elif self.plano == "Premium":
            print("Pode assistir o filme: ", nome_filme)
            self.__historico.append(nome_filme)
        elif self.plano == "Standard" and plano_filme == "Basic":
            print("Pode assistir o filme: ", nome_filme)
            self.__historico.append(nome_filme)
        else:
            print("Você não pode assistir o filme: ", nome_filme, ". Faça upgrade do seu plano.")

    def listar_historico(self):
        for film in self.__historico:
            print("Você já assistiu: ", film)

    def incluir(self):
        print("Se você tiver o plano Basic, só possui acesso a 1 (um) aparelho simultâneo.")
        print("Se você tiver o plano Standard, possui acesso a 2 (dois) aparelhos simultâneos.")
        print("Se você tiver o plano Premium, possui acesso a 4 (quatro) aparelhos simultâneos.")