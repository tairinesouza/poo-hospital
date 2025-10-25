class medico:
    dic_cad_medico={}

    def __init__(self, nomeMedico, crmMedico, espMedico):
        self.nome = nomeMedico
        self.crm = crmMedico
        self.esp = espMedico

    def apresentar(self):
            print(f"Olá, meu nome é {self.nome} , meu CRM é  {self.crm} , minha especialização é {self.esp}") 

    def CadMedico(self):
         self.dic_cad_medico[self.nome] = {"crmMedico": self.crm, "espMedico": self.esp}
    
    def ListarMedico (self, nome):
        try:
             nomeEncontrado = self.dic_cad_medico[nome]
        except (KeyError):
             print ("nome não existente")

        else:
             return nomeEncontrado
        
        finally:
             print("Operação concluída")
