import requests
import pandas as pd

TOKEN = "XXXXXX"

URL = "https://usopessoal3.pipedrive.com/api/v1/deals"

def carregar_deals():
    todos_dados = []
    start = 0
    limit = 100

    while True:
        params = {
            "api_token": TOKEN,
            "start": start,
            "limit": limit
        }

        response = requests.get(URL, params=params)
        response.raise_for_status()

        resposta = response.json()

        # Se não houver dados, encerra
        if not resposta.get("data"):
            break

        # Adiciona os registros da página
        todos_dados.extend(resposta["data"])

        # Informativo
        print(f"Registros baixados: {len(todos_dados)}")

        # Verifica se há próxima página
        paginacao = resposta.get("additional_data", {}).get("pagination", {})

        if not paginacao.get("more_items_in_collection", False):
            break

        # Próxima página
        start = paginacao["next_start"]

    # Cria um único DataFrame
    df = pd.json_normalize(todos_dados)

    return df


# Executa
df = carregar_deals()

print(df.head())
print(f"\nTotal de registros: {len(df)}")
print(f"Total de colunas: {len(df.columns)}")