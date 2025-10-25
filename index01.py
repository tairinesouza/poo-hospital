import aula07POO1 as a

user01 = a.usuario("JP", "00/00/0000",2) 

user01.apresentar()

print(f"Nome: {user01.nome}")
print(f"modelo: {user01.dtNasc}")
print(f"Filhos: {user01.filhos}")

user02 = a.usuario("Maria", "00/00/0000",3) 