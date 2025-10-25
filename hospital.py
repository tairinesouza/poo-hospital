dic={}
def cad_pac():
  nome =input("nome do paciente: ")
  cpf=int(input("informe o cpf do paciente: "))
  idade=int(input("informe a idade do paciente: "))
  acom=input("informa o nome do companhante: ")
  med=input("informe o nome do médico: ")


  dic[nome]={"cpf":cpf,"idade":idade,"acom ":acom,"med":med}


def listar_pac(nome=None):
    if not dic:
        print("Não há pacientes cadastrados.")
        return
    if nome is None:
        print("\n--- Lista de Pacientes ---")
        for nome, dados in dic.items():
            print(f"Nome: {nome}")
            for chave, valor in dados.items():
                print(f"  {chave.capitalize()}: {valor}")
            print("-" * 20)
    else:
        try:
            paciente_encontrado = dic[nome]
            print(f"\n--- Paciente Encontrado ---")
            print(f"Nome: {nome}")
            for chave, valor in paciente_encontrado.items():
                print(f"  {chave.capitalize()}: {valor}")
            print("-" * 20)
        except KeyError:
            print(f"Paciente '{nome}' não cadastrado.")
        finally:
            print("Operação concluída.")


dic_cad_med={}
def cad_medico():
  nome =input("nome do médico: ")
  crm=int(input("informe o crm do médico: "))
  esp=input("informe a especialidade do médico: ")
  print("Médico cadastrado com sucesso!")

  dic_cad_med[nome]={"crm":crm,"esp":esp}
  print(dic_cad_med)


def listar_medicos(nome=None):
    if not dic_cad_med:
        print("Não há médicos cadastrados.")
        return
    if nome is None:
        print("\n--- Lista de Médicos ---")
        for nome, dados in dic_cad_med.items():
            print(f"Nome: {nome}")
            for chave, valor in dados.items():
                print(f"  {chave.capitalize()}: {valor}")
            print("-" * 20)
    else:
        try:
            medico_encontrado = dic_cad_med[nome]
            print(f"\n--- Médico Encontrado ---")
            print(f"Nome: {nome}")
            for chave, valor in medico_encontrado.items():
                print(f"  {chave.capitalize()}: {valor}")
            print("-" * 20)
        except KeyError:
            print(f"Médico '{nome}' não cadastrado.")
        finally:
            print("Operação concluída.")


dic_cad_qua={}
def cad_qua():
    qua=input("informe o número do quarto: ")
    print("Quarto cadastrado com sucesso!")

    dic_cad_qua[qua]={"numero":qua}
    print(dic_cad_qua)


def listar_quartos(numero=None):
    if not dic_cad_qua:
        print("Não há quartos cadastrados.")
        return
    if numero is None:
        print("\n--- Lista de Quartos ---")
        for num, dados in dic_cad_qua.items():
            print(f"Número do Quarto: {num}")
            print("-" * 20)
    else:
        try:
            quarto_encontrado = dic_cad_qua[numero]
            print(f"\n--- Quarto Encontrado ---")
            print(f"Número do Quarto: {numero}")
            print("-" * 20)
        except KeyError:
            print(f"Quarto '{numero}' não cadastrado.")
        finally:
            print("Operação concluída.")


dic_cad_acom={}
def cad_acom():
    acom =input("informe o nome do acompanhante: ")
    print("Acompanhante cadastrado com sucesso!")

    dic_cad_acom[acom]={"acompanhante":acom}
    print(dic_cad_acom)


def listar_acom(nome=None):
    if not dic_cad_acom:
        print("Não há acompanhantes cadastrados.")
        return
    if nome is None:
        print("\n--- Lista de Acompanhantes ---")
        for nome, dados in dic_cad_acom.items():
           print(f"Nome: {nome}")
           print("-" * 20)
    else:
        try:
            acompanhante_encontrado = dic_cad_acom[nome]
            print(f"\n--- Acompanhante Encontrado ---")
            print(f"Nome: {nome}")
            print("-" * 20)
        except KeyError:
            print(f"Acompanhante '{nome}' não cadastrado.")
        finally:
            print("Operação concluída.")


def menu():
    while True:
        print("\n--- Sistema Hospitalar ---")
        print("1. Cadastrar Paciente")
        print("2. Listar Pacientes")
        print("3. Cadastrar Médico")
        print("4. Listar Médicos")
        print("5. Cadastrar Quarto")
        print("6. Listar Quartos")
        print("7. Cadastrar Acompanhante")
        print("8. Listar Acompanhantes")
        print("9. Sair")

        choice = input("Escolha uma opção: ")

        if choice == '1':
            cad_pac() # Call function to register patient
        elif choice == '2':
           listar_pac() # Call function to list patients
        elif choice == '3':
            cad_medico() # Call function to register doctor
        elif choice == '4':
            listar_medicos() # Call function to list doctors
        elif choice == '5':
           cad_qua() # Call function to register room
        elif choice == '6':
           listar_quartos() # Call function to list rooms
        elif choice == '7':
             cad_acom() # Call function to register companion
        elif choice == '8':
            listar_acom() # Call function to list companions
        elif choice == '9':
            print("Saindo do sistema.")
            break
        else:
            print("Opção inválida. Tente novamente.")

menu()