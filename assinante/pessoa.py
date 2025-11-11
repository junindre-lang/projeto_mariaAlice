class Pessoa:
    def _init_(self, nome, email, senha):
        self.nome = nome
        self.__email = email
        self.__senha = senha

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, novoemail):
        self.__email = novoemail

    @property
    def senha(self):
        return self.__senha

    @senha.setter
    def senha(self, novasenha):
        self.__senha = novasenha

    def incluir(self):
        print("Você não possui aparelhos.")



p = Pessoa("Malina", "mm@gmail", "15112808")
p.incluir()