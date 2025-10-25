import Usuario as us

nome = input("Digite seu nome:  ")
dataNasc = input("Digite sua data de Nascimento:  ").strip()
dd = dataNasc[0:2]
mm = dataNasc[2:4]
aaaa = dataNasc[4:8]

data_formatada ="/".join([dd,mm,aaaa])
qntFilhos = int(input("digite a quantidade de filhos que você possue:  "))

if (qntFilhos < 0):

            raise Exception("quantidade de filhos invalido")

user01 = us.usuario(nome, data_formatada, qntFilhos)

user01.CadastrarUsuario()
user01.apresentar()

nomeBuscado = input("Qual nome deseja consultar:"  ).strip()
dadosEncontrados = user01.ListarUsuario(nomeBuscado)

print (dadosEncontrados)