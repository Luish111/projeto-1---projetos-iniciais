import tkinter as tk
from tkinter import messagebox

# Função que verifica anagramas
def anagramas(lista):
    referencia = sorted(lista[0].lower())
    for palavra in lista[1:]:
        if sorted(palavra.lower()) != referencia:
            return False
    return True

# Função chamada quando o usuário clica no botão
def verificar():
    texto = entrada.get("1.0", tk.END).strip()  # pega o texto da caixa
    palavras = [p.strip() for p in texto.split("\n") if p.strip()]  # separa por linha
    if len(palavras) < 2:
        messagebox.showwarning("Aviso", "Digite pelo menos 2 palavras!")
        return
    if anagramas(palavras):
        messagebox.showinfo("Resultado", "✅ As palavras são anagramas!")
    else:
        messagebox.showinfo("Resultado", "❌ As palavras não são anagramas!")

# Criando a janela
janela = tk.Tk()
janela.title("Verificador de Anagramas")

# Label
label = tk.Label(janela, text="Digite uma palavra por linha:")
label.pack(pady=5)

# Caixa de texto
entrada = tk.Text(janela, height=10, width=30)
entrada.pack(pady=5)

# Botão
botao = tk.Button(janela, text="Verificar", command=verificar)
botao.pack(pady=10)

# Inicia a janela
janela.mainloop()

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
