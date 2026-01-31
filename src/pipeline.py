from src.io import carregar_data
from src.cleaning import *
from src.validation import *
from src.features import *


def executar_pipeline(caminho):
    df = carregar_data(caminho)

    df = tratamento_dados_numericos(df,["Quantity", "Price Per Unit","Total Spent"])
    df = recuperacao_dados(df, "Total Spent",["Quantity", "Price Per Unit"])
    df = tratamento_dados_texto(df,["Item","Payment Method","Location"])
    df = tratamento_dados_datas(df,"Transaction Date")

    validacao(df)

    df = features_data(df, "Transaction Date")
    df = features_ticket(df, "Total Spent")
    return df