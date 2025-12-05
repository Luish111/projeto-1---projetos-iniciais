
#inicio
print("vamos verificar se as palavras sao anagramas")
quantidade = int(input("quantas palavras voce quer verificar? "))

palavras = []
for i in range(quantidade):
    while True:
        palavra = input("digite sua palavra: ")
        if palavra:
            palavras.append(palavra.lower()) 
            break
        else:
            print("palavra invalida, tente novamente")

def anagramas(lista):
    referencia = sorted(lista[0].lower())
    for palavra in lista[1:]:
        if sorted(palavra.lower()) != referencia:
            return False
    return True
if anagramas(palavras):
    print("São anagramas!")
else:
    print("Não são anagramas!")
