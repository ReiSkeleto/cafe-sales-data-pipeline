import pandas as pd
import glob

def carregar_data(arqui):
    arquivo = glob.glob(arqui)
    if not arquivo:
        raise FileNotFoundError ('[ERRO] Arquivo inxistente, coloque um arquivo .csv na pasta "dados"')
    df = pd.read_csv(arquivo[0])
    return df