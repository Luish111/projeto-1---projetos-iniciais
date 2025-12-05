import requests

from tkinter import *

from bs4 import BeautifulSoupD

janela = Tk()
janela.title("Procura de tenis")
modelo_de_tenis = Label(janela, text="click no botão para ver os modelos dos tênis")
modelo_de_tenis.grid(column=0, row=0)

janela.mainloop()

""" pagina = requests.get("https://www.netshoes.com.br/")
dados_tenis = BeautifulSoup(pagina.text, 'html.parser')
print(dados_tenis.prettify())


modelo_de_tenis = input("Digite qual modelo você está procurando: ")
valor_do_tenis = int(input("Digite o valor que você gostaria de gastar: ")) 

print("voce quer gastar: ", valor_do_tenis, "em um", modelo_de_tenis)

 """