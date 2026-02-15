import pandas as pd

dados = pd.read_csv(
    "dados.csv",
    sep=";",
    engine="python",
    encoding="utf-8"
)

print("INFORMAÇÕES DO DATASET ORIGINAL")
print(dados.info())

print("\nPRIMEIRAS LINHAS")
print(dados.head())

print("\nÚLTIMAS LINHAS")
print(dados.tail())

dados_tratados = dados.copy()

dados_tratados["Calories"] = dados_tratados["Calories"].fillna(0)

print("\nApós substituir valores nulos de Calories por 0:")
print(dados_tratados)

dados_tratados["Date"] = dados_tratados["Date"].fillna("1900/01/01")

print("\nApós substituir valores nulos de Date por 1900/01/01:")
print(dados_tratados)

dados_tratados["Date"] = dados_tratados["Date"].replace("1900/01/01", pd.NaT)

dados_tratados["Date"] = dados_tratados["Date"].replace(
    "20201226",
    pd.to_datetime("20201226", format="%Y%m%d")
)

dados_tratados["Date"] = pd.to_datetime(
    dados_tratados["Date"],
    format="%Y/%m/%d"
)

print("\nApós conversão da coluna Date para datetime:")
print(dados_tratados)

dados_tratados = dados_tratados.dropna(subset=["Date"])

print("\nDataset final após remover registros nulos:")
print(dados_tratados)