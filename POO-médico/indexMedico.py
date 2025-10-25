import medico as us

nomeMedico = input("Digite o nome do médico:  ")
crmMedico = input("Digite o Crm do Médico:  ").strip()
espMedico = input("Digite a especialização do médico:  ")


user01 = us.medico(nomeMedico, crmMedico, espMedico)

user01.CadMedico()
user01.apresentar()

nomeBuscado = input("Qual nome deseja consultar:"  ).strip()
dadosEncontrados = user01.ListarMedico(nomeBuscado)

print (dadosEncontrados)

import paciente as ap

nome = input("Nome do paciente: ").strip().title()
cpf = input("CPF (apenas números): ").strip()
dtNasc = input("Idade: ").strip()
acomp = input("Nome do acompanhante: ").strip().title()
medico = input("Nome do médico: ").strip().title()


user02 = ap.paciente(nome, cpf, dtNasc,acomp, medico )

user02.dic_cad_paciente()
user02.apresentar()

nomeBuscado = input("Qual nome deseja consultar:"  ).strip()
dadosEncontrados = user02.ListarPaciente(nomeBuscado)

print (dadosEncontrados)