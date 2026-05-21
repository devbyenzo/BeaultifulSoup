# 🌐 Web Scraping com Beautiful Soup

> Projeto simples de Web Scraping utilizando **Python**, **Requests** e **BeautifulSoup4** para extração de informações HTML.

---

# 📖 Sobre o Projeto

Este projeto foi desenvolvido com o objetivo de estudar os conceitos fundamentais de:

- Web Scraping
- Manipulação de HTML
- Extração de elementos
- Parsing de páginas
- Automação de coleta de dados

A aplicação realiza a leitura de um arquivo HTML local (`index.html`) e utiliza a biblioteca **BeautifulSoup** para localizar elementos específicos da página, retornando:

- Nome do produto
- Preço do produto

---

# 🛠️ Tecnologias Utilizadas

- Python 3
- BeautifulSoup4
- Requests

---

# 📂 Estrutura do Projeto

```bash
📦 webscraping-beautifulsoup
 ┣ 📜 main.py
 ┣ 📜 index.html
 ┗ 📜 README.md
```

---

# ⚙️ Como Funciona

O script:

1. Abre um arquivo HTML local
2. Faz o parsing do conteúdo HTML
3. Busca elementos específicos utilizando:
   - `find()`
   - `class_=''`
4. Exibe os dados encontrados no terminal

---

# 📄 Código Principal

```python
from bs4 import BeautifulSoup
import requests

with open('index.html', 'r', encoding='utf-8') as arquivo:
    conteudo = arquivo.read()

site = BeautifulSoup(conteudo, 'html.parser')

nome_produto = site.find('div', class_='nome')
preco_produto = site.find('div', class_='preco')

print(nome_produto.text)
print(preco_produto.text)
```

---

# ▶️ Como Executar

## 1️⃣ Clone o repositório

```bash
git clone https://github.com/seuusuario/webscraping-beautifulsoup.git
```

---

## 2️⃣ Acesse a pasta do projeto

```bash
cd webscraping-beautifulsoup
```

---

## 3️⃣ Instale as dependências

```bash
pip install beautifulsoup4 requests
```

---

## 4️⃣ Execute o projeto

```bash
python main.py
```

---

# 📌 Exemplo de Saída

```bash
Notebook Gamer RTX
R$ 5.499,90
```

---

# 🧠 Conceitos Estudados

- HTML Parsing
- Seleção de elementos HTML
- Classes CSS
- Manipulação de texto
- Estruturação de scraping
- Automação simples

---

# 🚀 Possíveis Melhorias Futuras

- Scraping de sites reais
- Extração de múltiplos produtos
- Integração com APIs
- Salvamento em JSON/CSV
- Interface gráfica
- Dashboard Web
- Scraping assíncrono

---

# 👨‍💻 Autor

Desenvolvido por **Enzo Pietrantonio**

- GitHub: https://github.com/devbyenzo

---

# ⭐ Objetivo

Projeto desenvolvido para fins de estudo e prática em Web Scraping utilizando Python.
