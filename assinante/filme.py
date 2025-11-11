class Filme:
    def _init_(self, nome_filme, plano_filme, genero):
        self.nome_filme = nome_filme
        self.lista_plano_filme = ["Basic", "Standard", "Premium"]
        if plano_filme in self.lista_plano_filme:
            self.__plano_filme = plano_filme
        else:
            self.plano_filme = input("Plano não existente. Digite o plano novamente: ")
        self.genero = genero

    @property
    def plano_filme(self):
        return self.__plano_filme

    @plano_filme.setter
    def plano_filme(self, novo_plano_filme):
        self.plano_filme = novo_plano_filme