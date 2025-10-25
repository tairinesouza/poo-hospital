class usuario:
    def __init__(self, nomeEntrada, dtNascEntrada, filhosEntrada):
        self.nome = nomeEntrada
        self.dtNasc = dtNascEntrada
        self.filhos = filhosEntrada

    def apresentar(self):
            print(f"Olá, meu nome é {self.nome} nasci em {self.dtNasc}") 
 

        


