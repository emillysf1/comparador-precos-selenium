# Comparador de Preços Automatizado (Web Scraping)

Pipeline de coleta, limpeza e análise de preços desenvolvido em Python com Selenium. O script automatiza a pesquisa de produtos no Google Shopping por categoria, filtra acessórios e anomalias de preço (*outliers*), classifica as avaliações das lojas e exibe um ranking com as 3 melhores ofertas.

## Pipeline de Dados (ETL)

- **Extração (Extract):** Automação de navegação no Google Shopping com esperas explícitas (`WebDriverWait`), contornos básicos de bloqueio de automação e captura estruturada dos cards de produtos.
- **Limpeza e Transformação (Transform):**
  - Sanitização de strings monetárias (`R$`, pontos e vírgulas) e conversão para `float`.
  - Extração e normalização de notas de avaliação via fatiamento de texto (`split`).
  - Filtragem de links diretos das lojas, descartando URLs internas de suporte.
  - Tratamento de dados ausentes e elementos dinâmicos com blocos `try/except`.
- **Filtragem de Outliers:**
  - Bloqueio inteligente de acessórios, peças e itens secundários com base na categoria escolhida pelo usuário.
  - Corte matemático dinâmico que descarta anúncios com valor inferior a 25% do maior preço coletado na busca, evitando distorções no ranking.
- **Análise e Saída (Load):** Classificação das notas dos produtos (*Boa*, *Regular*, *Ruim* ou *Sem avaliação*) e ordenação crescente por preço para exibir o Top 3.

## Tecnologias Utilizadas

- **Python 3**
- **Selenium WebDriver**

## Como Executar o Projeto

1. Clone este repositório:
```bash
git clone https://github.com
```

2. Instale a biblioteca necessária:
```bash
pip install selenium
```

3. Execute o script:
```bash
python precos.py
```

## Exemplo de Saída

```text
Tipos de produto:
1. Eletrônicos
2. Jogos | Mídia
3. Móveis
4. Eletrodomésticos
5. Acessórios para eletrônicos
6. Outros
Escolha o tipo de produtos: 1
Qual produto deseja verificar: ps5

==================================================
TOP 3 MELHORES OFERTAS PARA: PS5
==================================================

1º LUGAR: Sony Console PlayStation 5 Slim Digital
Preço: R\$ 4799.90
Avaliação: 4.6 - Boa
Link: https://...
--------------------------------------------------
```
