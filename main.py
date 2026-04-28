import requests
import pandas as pd
import sqlite3

def extrair_indicadores():
    # Adicionamos os parâmetros dataInicial e dataFinal na URL
    url = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.11/dados?formato=json&dataInicial=28/04/2016&dataFinal=28/04/2026"
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        data = response.json()
        df = pd.DataFrame(data)
        df['data'] = pd.to_datetime(df['data'], format='%d/%m/%Y')
        df['valor'] = df['valor'].astype(float)
        return df
    else:
        print(f"Erro: {response.status_code}")
        return None

df = extrair_indicadores()
if df is not None:
    print(df.head())
