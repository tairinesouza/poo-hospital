# -----------------------------
# SISTEMA HOSPITALAR - BACKEND
# -----------------------------
# Autor: Professor GPT
# Linguagem: Python 3
# Padrão: Orientação a Objetos
# -----------------------------

# --- MODELOS DE DADOS ---
class Paciente:
    def __init__(self, nome, cpf, idade, acompanhante, medico):
        self.nome = nome
        self.cpf = cpf
        self.idade = idade
        self.acompanhante = acompanhante
        self.medico = medico

    def __str__(self):
        return (f"Nome: {self.nome}\n"
                f"CPF: {self.cpf}\n"
                f"Idade: {self.idade}\n"
                f"Acompanhante: {self.acompanhante}\n"
                f"Médico: {self.medico}\n")


class Medico:
    def __init__(self, nome, crm, especialidade):
        self.nome = nome
        self.crm = crm
        self.especialidade = especialidade

    def __str__(self):
        return (f"Nome: {self.nome}\n"
                f"CRM: {self.crm}\n"
                f"Especialidade: {self.especialidade}\n")


class Acompanhante:
    def __init__(self, nome):
        self.nome = nome

    def __str__(self):
        return f"Nome: {self.nome}\n"


class Quarto:
    def __init__(self, numero):
        self.numero = numero

    def __str__(self):
        return f"Número do quarto: {self.numero}\n"


# --- BANCO DE DADOS SIMPLES (EM MEMÓRIA) ---
class SistemaHospitalar:
    def __init__(self):
        self.pacientes = {}
        self.medicos = {}
        self.acompanhantes = {}
        self.quartos = {}

    # --- PACIENTES ---
    def cadastrar_paciente(self):
        try:
            nome = input("Nome do paciente: ").strip().title()
            cpf = input("CPF (apenas números): ").strip()
            idade = int(input("Idade: "))
            acompanhante = input("Nome do acompanhante: ").strip().title()
            medico = input("Nome do médico: ").strip().title()

            if not nome or not cpf:
                raise ValueError("Nome e CPF são obrigatórios.")

            self.pacientes[nome] = Paciente(nome, cpf, idade, acompanhante, medico)
            print("\n Paciente cadastrado com sucesso!\n")
        except ValueError as e:
            print(f" Erro no cadastro: {e}")

    def listar_pacientes(self):
        if not self.pacientes:
            print("Não há pacientes cadastrados.")
            return
        print("\n--- LISTA DE PACIENTES ---")
        for paciente in self.pacientes.values():
            print(paciente)
            print("-" * 25)

    # --- MÉDICOS ---
    def cadastrar_medico(self):
        try:
            nome = input("Nome do médico: ").strip().title()
            crm = input("CRM: ").strip()
            especialidade = input("Especialidade: ").strip().title()

            if not nome or not crm:
                raise ValueError("Nome e CRM são obrigatórios.")

            self.medicos[nome] = Medico(nome, crm, especialidade)
            print("\n Médico cadastrado com sucesso!\n")
        except ValueError as e:
            print(f" Erro no cadastro: {e}")

    def listar_medicos(self):
        if not self.medicos:
            print("Não há médicos cadastrados.")
            return
        print("\n--- LISTA DE MÉDICOS ---")
        for medico in self.medicos.values():
            print(medico)
            print("-" * 25)

    # --- QUARTOS ---
    def cadastrar_quarto(self):
        numero = input("Número do quarto: ").strip()
        if numero in self.quartos:
            print(" Este quarto já está cadastrado.")
            return
        self.quartos[numero] = Quarto(numero)
        print("\n Quarto cadastrado com sucesso!\n")

    def listar_quartos(self):
        if not self.quartos:
            print("Não há quartos cadastrados.")
            return
        print("\n--- LISTA DE QUARTOS ---")
        for quarto in self.quartos.values():
            print(quarto)
            print("-" * 25)

    # --- ACOMPANHANTES ---
    def cadastrar_acompanhante(self):
        nome = input("Nome do acompanhante: ").strip().title()
        if not nome:
            print(" O nome do acompanhante é obrigatório.")
            return
        self.acompanhantes[nome] = Acompanhante(nome)
        print("\n Acompanhante cadastrado com sucesso!\n")

    def listar_acompanhantes(self):
        if not self.acompanhantes:
            print("Não há acompanhantes cadastrados.")
            return
        print("\n--- LISTA DE ACOMPANHANTES ---")
        for acomp in self.acompanhantes.values():
            print(acomp)
            print("-" * 25)


# --- MENU PRINCIPAL ---
def menu():
    sistema = SistemaHospitalar()
    while True:
        print("\n=== SISTEMA HOSPITALAR ===")
        print("1. Cadastrar Paciente")
        print("2. Listar Pacientes")
        print("3. Cadastrar Médico")
        print("4. Listar Médicos")
        print("5. Cadastrar Quarto")
        print("6. Listar Quartos")
        print("7. Cadastrar Acompanhante")
        print("8. Listar Acompanhantes")
        print("9. Sair")

        opcao = input("Escolha uma opção: ").strip()

        match opcao:
            case "1": sistema.cadastrar_paciente()
            case "2": sistema.listar_pacientes()
            case "3": sistema.cadastrar_medico()
            case "4": sistema.listar_medicos()
            case "5": sistema.cadastrar_quarto()
            case "6": sistema.listar_quartos()
            case "7": sistema.cadastrar_acompanhante()
            case "8": sistema.listar_acompanhantes()
            case "9":
                print("Saindo do sistema. Até logo!")
                break
            case _:
                print(" Opção inválida. Tente novamente.")

# Executa o menu
if __name__ == "__main__":
    menu()
