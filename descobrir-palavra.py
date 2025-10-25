import random

frase_original = "Quanto mais a gente rala, mais a gente cresce"

frase_para_mostrar = frase_original

palavras = [p.strip(".,!?;:") for p in frase_original.split()]

palavra_secreta = random.choice(palavras)

palavras_embaralhadas = palavras[:]

random.shuffle(palavras_embaralhadas)

frase_embaralhada = " ".join(palavras_embaralhadas)

print("Frase embaralhada:", frase_embaralhada)

tentativas = 3
acertou = False

for tentativa in range(1, tentativas + 1):

    palpite = input(f"Tentativa {tentativa}/{tentativas} - Qual é a palavra secreta? ").strip().lower()

    if palpite == palavra_secreta.lower():

        print("Parabéns! Você encontrou a palavra secreta!")
        acertou = True
        break
    else:
        print("Não foi dessa vez.")

if not acertou:
    print(f"\nA palavra secreta era: {palavra_secreta}")

print("\nFrase original:", frase_para_mostrar.upper())
