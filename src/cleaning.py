import pandas as pd
import numpy as np
import glob

def tratamento_dados_numericos(df,colunas):
    df["Quantity"] = np.where(df["Quantity"]=="two", 2, df["Quantity"])
    df[colunas] = df[colunas].apply(pd.to_numeric, errors="coerce")
    return df

def recuperacao_dados(df, colun_total,colun_dados):
    x,y = colun_dados
    non_null = (
    df[x].notna() &
    df[y].notna()  
    )
    df.loc[non_null,colun_total] = df.loc[non_null, x] * df.loc[non_null,y]
    df[colun_total] = np.where(df[colun_total] < 0, np.nan, df[colun_total])

    non_null = (
        df[y].notna() &
        df[colun_total].notna() &
        df[x].isna()
    )
    df.loc[non_null,x] = df.loc[non_null,colun_total] / df.loc[non_null,y]

    non_null = (
        df[x].notna() &
        df[colun_total].notna() &
        df[y].isna()
    )
    df.loc[non_null,y] = df.loc[non_null,colun_total] / df.loc[non_null,x]
    return df

#Tratamento de dados em texto
def tratamento_dados_texto(df,colunas):
    df[colunas] = df[colunas].replace(
        ["UNKNOWN", "ERROR"],
        pd.NA
    )
    return df

def tratamento_dados_datas(df,coluna):
    df[coluna] = df[coluna].apply(pd.to_datetime, errors="coerce")
    return df