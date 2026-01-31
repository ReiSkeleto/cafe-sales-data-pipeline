import pandas as pd

def validacao(df):    
    if df["Transaction Date"].isna().sum() == 0:
        print("Datas válidas: ✔")
    else:
        print(f'Datas válidas: ❌/ {df["Transaction Date"].isna().sum()} datas nulas')

    if df["Quantity"].isna().mean() *100 > 4:
        print("⚠ Quantity com mais de 4% de NaN")

    if (df["Total Spent"]<0).sum() > 0:
        print(f"❌ Total Spent com valores negativos ({(df["Total Spent"]<0).sum()} linhas)")

    #Alerta de dados não confiaveis
    if df["Total Spent"].isna().mean() *100 > 40:
        print("⚠ Total Spent com mais de 40% de NaN")

    if df["Price Per Unit"].isna().mean() *100 > 40:
        print("⚠ Price Per Unit com mais de 40% de NaN")

    if df["Quantity"].isna().mean() *100 > 40:
        print("⚠ Quantity com mais de 40% de NaN")

    if df["Transaction Date"].isna().mean() *100 > 40:
        print("⚠ Transaction Date com mais de 40% de NaN")
