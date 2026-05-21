# Autor: Enzo Pietrantonio
# Projeto - Web Scraping - Beautiful Soup

# Importação das bibliotecas necessárias
from bs4 import BeautifulSoup
import requests

# URL da página que será acessada
with open ('index.html', 'r', encoding='utf-8') as arquivo:
    conteudo = arquivo.read()

# Leitura do HTML
site = BeautifulSoup(conteudo, 'html.parser')

# Obtenção dos elementos da  o (.find ele busca o primeiro elemento que corresponda ao nome da classe logo, o notbook, e o preço dele :P)
nome_produto = site.find('div', class_='nome')
preco_produto = site.find('div', class_='preco')

# Impressão dos elementos 
print(nome_produto.text)
print(preco_produto.text)
