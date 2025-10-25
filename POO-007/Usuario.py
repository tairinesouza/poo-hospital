class usuario:
    dic={}

    def __init__(self, nomeEntrada, dtNascEntrada, filhosEntrada):
        self.nome = nomeEntrada
        self.dtNasc = dtNascEntrada
        self.filhos = filhosEntrada

    def apresentar(self):
            print(f"Olá, meu nome é {self.nome} nasci em {self.dtNasc}") 

    def CadastrarUsuario(self):
         self.dic[self.nome] = {"data_nasc": self.dtNasc, "qntFilhos": self.filhos}
    
    def ListarUsuario (self, nome):
        try:
             nomeEncontrado = self.dic[nome]
        except (KeyError):
             print ("nome não existente")

        else:
             return nomeEncontrado
        
        finally:
             print("Operação concluída")