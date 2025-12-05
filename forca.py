#gerar uma palvra aleatória
#verificar se a letra está na palavra
#verificar se a letra já foi digitada  
#verificar se o jogador ganhou ou perdeu
#mostrar a palavra com as letras acertadas
#mostrar o número de tentativas restantes
#mostrar se ele quer jogar novamente
import random
from lista_palavras import palavras  

palavra = random.choice(palavras)
letras_da_palavra = print("sua palavra contém: ")
Tentativas_Restantes = 6
letras_digitadas = []
Ganhou = False
Chute = ""
while Ganhou == False and Tentativas_Restantes > 0:
    print(f"Vc tem {Tentativas_Restantes} chances")

    for letra in palavra:
        if letra.lower() in letras_digitadas:
            print(letra, end=" ")
        else:
            print(" _ ", end=" ")
    Chute = input("Escolha a letra para adivinhar: ").lower()
    if Chute in letras_digitadas:
        print("perdeu!")
        Tentativas_Restantes -=1
    letras_digitadas.append(Chute.lower())
    if Chute not in palavra.lower():
        Tentativas_Restantes -=1
    if palavra == letras_digitadas:
        print("Good")
    for letra in palavra:
        if letra.lower() not in letras_digitadas:
            Ganhou = False
            break
        else:
            Ganhou = True
if Ganhou:
    print("ganhou a palavra era: ", palavra)
else:
    print("perdeu a palavra era: ", palavra)
