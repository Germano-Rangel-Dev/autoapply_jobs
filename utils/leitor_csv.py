import pandas as pd

def ler_vagas(caminho):
    df=pd.read_csv(caminho)
    return df.to_dict(orient="records")