from src.pipeline import executar_pipeline
from pathlib import Path
from src.pipeline import executar_pipeline

# cria o diretório se não existir
Path("data/processed").mkdir(parents=True, exist_ok=True)

if __name__ == "__main__":
    df = executar_pipeline("Projeto/dados/*.csv")
    df.to_csv("data/processed/dados_tratados.csv", index=False)