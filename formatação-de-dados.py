cpf = input("digite o numero do cpf:").strip()
while not cpf.isdigit() or len(cpf) != 11:
    if not cpf.isdigit():
        print("Digite apenas números")
    else:
        print("CPF deve ter 11 dígitos.")
    cpf = input("digite o numero do cpf:").strip()

print("ok!")
print(f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}")

rg = input("digite o numero do rg:").strip()
while not rg.isdigit() or len(rg) != 10:
    if not rg.isdigit():
        print("Digite apenas números")
    else:
        print("O RG deve ter 10 dígitos.")
    rg = input("digite o numero do rg:").strip()

print("ok!")
print(f"{rg[:2]}.{rg[2:5]}.{rg[5:8]}-{rg[8:]}")

print("ok!")
print(f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}")

nasc = input("digite a sua data de nascimento (DDMMAAAA): ").strip()

while True:
    if not nasc.isdigit():
        print("Digite apenas números.")
    elif len(nasc) != 8:
        print("A data de nascimento deve ter 8 números (formato DDMMAAAA).")
    else:
        dia = int(nasc[:2])
        mes = int(nasc[2:4])
        ano = int(nasc[4:])
        if dia < 1 or dia > 31:
            print("O dia deve estar entre 01 e 31.")
        elif mes < 1 or mes > 12:
            print("O mês deve estar entre 01 e 12.")
        elif ano <= 1909:
            print("O ano deve ser maior que 1909.")
        else:
            break  # Tudo certo, sai do loop
    nasc = input("digite a sua data de nascimento (DDMMAAAA): ").strip()

print("ok!")
print(f"{nasc[:2]}/{nasc[2:4]}/{nasc[4:]}")
