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

print("Tipos de produto:\n1. Eletrônicos\n2. Jogos | Mídia\n3. Móveis\n4. Eletrodomésticos\n5. Acessórios para eletrônicos\n6. Outros")
categoria = input("Escolha o tipo de produtos: ").strip()

produto = input("Qual produto deseja verificar: ").strip().upper()

if categoria == "1":
    palavras_bloqueadas = [
        "jogo", "jogos", "game", "mídia", "midia", "cd", "disco",
        "controle", "dualsense", "capa", "suporte", "base", "fone", "adesivo",
        "collection", "vol.", "bundle", "deluxe", "standard", "midia fisica", "mídia física", "portal"
    ]

elif categoria == "2":
    palavras_bloqueadas = [
        "console", "aparelho", "videogame", "slim", "pro", "825gb",
        "1tb", "2tb", "edição digital", "controle", "dualsense",
        "headset", "fone", "base", "suporte", "capa", "skin", "cabo",
        "carregador", "volante", "câmera", "camera"
    ]

elif categoria == "3":
    palavras_bloqueadas = [
        "capa", "protetor", "manta", "forro", "toalha", "saia", "impermeável", 
        "impermeavel", "puxador", "maçaneta", "macaneta", "dobradiça", "dobradica",
        "corrediça", "corredica", "trilho", "fechadura", "chave", "parafuso", "pé", 
        "pés", "rodízio", "rodinha", "amortecedor", "pistão", "pistao",
        "almofada", "encosto", "assento", "braço", "tampo", "porta avulsa", 
        "gaveta avulsa", "prateleira avulsa", "espuma", "tecido", "tinta", 
        "cola", "kit reparo", "miniatura", "boneca", "barbie", "casinha", "brinquedo", "lego"
    ]

elif categoria == "4":
    palavras_bloqueadas = [
        "peça", "peca", "reposição", "reposicao", "original", "compatível", "compativel",
        "borracha", "gaxeta", "vedação", "vedacao", "placa", "módulo", "modulo", "sensor", 
        "termostato", "timer", "motor", "compressor", "ventoinha", "hélice", "helice", 
        "turbina", "resistência", "resistencia", "queimador", "boca de fogão", "trempe", 
        "grade", "botão", "botao", "manípulo", "manipulo", "puxador", "dobradiça", "dobradica",
        "prato", "cruzeta", "anel giratório", "mica", "magnetron", "filtro", "refil", "mangueira", 
        "válvula", "valvula", "bomba", "correia", "polia", "rolamento", "retentor", "agitador", "cesto",
        "gaveta", "prateleira", "porta avulsa", "vidro da porta", "tampa",
        "copo", "jarra", "lâmina", "lamina", "faca", "arrastador", "acoplamento",
        "cabo", "fio", "plugue", "tomada", "adaptador", "extensão", "extensao",
        "cano", "tubo", "conexão", "conexao", "registro", "kit instalação",
        "gás", "gas", "fluido", "óleo", "oleo", "limpa", "limpador", "desengordurante", 
        "tira manchas", "descalcificante", "odorizador", "cheirinho", "pastilha", 
        "saco", "saquinho", "forma de gelo", "brinquedo", "infantil", "criança", "crianca", "miniatura"
    ]

elif categoria == "5":
    palavras_bloqueadas = [
        "smartphone", "celular", "aparelho", "console", "videogame",
        "notebook", "laptop", "computador", "pc gamer", "cpu",
        "televisão", "televisao", "smart tv", "monitor", "tablet", "ipad",
        "caixa de som", "soundbar", "home theater",
        "tela frontal", "display", "touch screen", "lcd", "vidro traseiro",
        "carcaça", "carcaca", "chassi", "tampa traseira",
        "bateria interna", "flex", "cabo flat", "conector de carga",
        "placa mãe", "placa mae", "placa principal", "processador",
        "memória ram", "memoria ram", "hd ", "ssd ", "cooler interno",
        "alto falante interno", "câmera traseira", "camera frontal",
        "botão power", "gaveta chip", "slot", "solda", "reparo",
        "caixa vazia", "somente caixa", "apenas caixa",
        "sucata", "retirada de peças", "com defeito", "não liga", "nao liga",
        "jogo", "jogos", "mídia física", "midia fisica", "gift card", "código", "codigo"
    ]

else:
    palavras_bloqueadas = []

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

produtos_validados = []

for item in produtos_encontrados:
    bloqueado = False
    for palavra in palavras_bloqueadas:
        if palavra in item["titulo"].lower():
            bloqueado = True
            break
    if not bloqueado:
        produtos_validados.append(item)

if len(produtos_validados) > 0:
    maior_preco = max(item["preco"] for item in produtos_validados)
    produtos_validados = [
        item for item in produtos_validados if item["preco"] >= maior_preco * 0.25
    ]

ranking = sorted(produtos_validados, key= lambda x: x["preco"])
top3 = ranking[:3]

print("\n" + "=" * 50)
print(f"TOP 3 MELHORES OFERTAS PARA: {produto}")
print("=" * 50)

for posicao, item in enumerate(top3, start=1):
    print(f"\n{posicao}º LUGAR: {item['titulo']}")
    print(f"Preço: R$ {item['preco']:.2f}")
    print(f"Avaliação: {item['avaliacao']}")
    print(f"Link: {item['link']}")
    print("-" * 50)

navegador.quit()