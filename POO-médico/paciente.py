class paciente:
    dic_cad_paciente={}

    def __init__(self, nomeEntrada, cpfEntrada, dtNascEntrada, acompanteEntrada, medicoEntrada):
        self.nome = nomeEntrada
        self.cpf = cpfEntrada
        self.dtNasc = dtNascEntrada
        self.acomp = acompanteEntrada
        self.medico = medicoEntrada

    def apresentar(self):
            print(f"O nome do paciente é {self.nome} , nasceu em {self.dtNasc} , está acompanhando de {self.acomp} e vai coonsulta com o médico {self.medico}") 

    def CadastrarPaciente(self):
         self.dic[self.nome] = { "numeroCPF": self.cpf, "data_nasc": self.dtNasc, "acompanhante": self.acomp, "médico": self.medico} 
    
    def ListarPaciente (self, nome):
        try:
             nomeEncontrado = self.dic[nome]
        except (KeyError):
             print ("nome não existente")

        else:
             return nomeEncontrado
        
        finally:
             print("Operação concluída")