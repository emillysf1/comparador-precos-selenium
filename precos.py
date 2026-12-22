import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options

opcoes = Options()
opcoes.add_argument("--disable-blink-features=AutomationControlled")

produto = input('Qual produto deseja verificar: ').strip().upper()

navegador = webdriver.Chrome(options=opcoes) #options=opcoes depois de webdrive é uma forma de passar as opções que foram definidas acima para o navegador
navegador.get('https://google.com.br') 

campo_pesquisa = WebDriverWait(navegador, 10).until(
    EC.visibility_of_element_located((By.NAME, 'q'))
) 
campo_pesquisa.send_keys(produto) 
campo_pesquisa.send_keys(Keys.ENTER)

time.sleep(2) #Vai determinar o tempo de espera para a apertar no botão de shopping

campo_clicavel = WebDriverWait(navegador, 10).until(
    EC.element_to_be_clickable((By.LINK_TEXT, 'Shopping')) #By e Shopping precisam estar no mesmo parênteses
)
navegador.execute_script("arguments[0].click();", campo_clicavel) #Esse comando vai clicar no botão de shopping, mesmo que ele esteja escondido ou não esteja visível na tela

time.sleep(5) #Vai determinar o tempo de espera para a página carregar

card = WebDriverWait(navegador, 10).until(EC.presence_of_element_located((By.TAG_NAME, "g-inner-card"))) #By.TAG_NAME é uma forma de localizar o elemento pelo nome da tag, nesse caso "g-inner-card" é a tag que contém as informações do produto
cards = navegador.find_elements(By.TAG_NAME, "g-inner-card")

print(len(cards))#len(cards) vai contar quantos cards foram encontrados na página

produtos_encontrados = [] #Lista vazia criada para armazenar o que for encontrado

for card in cards:
    if "R$" in card.text and "\n" in card.text:
        linhas = card.text.split("\n")
        try:
            titulo = linhas[0]
            preco_texto = linhas[1]
            preco_limpo = preco_texto.replace("R$", "").replace("agora", "").replace(".", "").replace(",", ".").strip()
            preco = float(preco_limpo)
            link = card.find_element(By.TAG_NAME, "a").get_attribute("href")
            print(titulo, "-->" ,preco)

            ultima_linha = linhas[-1]
            if "(" in ultima_linha and ")" in ultima_linha:
                nota_texto = ultima_linha.split("(")[0].replace(",", ".").strip()
                nota = float(nota_texto)

                if nota >= 4.5:
                    avaliacao = f"{nota} - Boa"
                elif nota >= 4.0 and nota <= 4.4:
                    avaliacao = f"{nota}- Regular"
                else:
                    avaliacao = f"{nota} - Ruim"
            else:
                avaliacao = "Sem avalição"

            produtos_encontrados.append({
                "titulo": titulo,
                "preco": preco,
                "avaliacao": avaliacao,
                "link": link
            })

        except (ValueError, NoSuchElementException):
            continue

print("Total de produtos salvos:", len(produtos_encontrados))

            