import pandas as pd
from sqlalchemy import create_engine

# 1. Configurações de Conexão
# Formato: postgresql://usuario:senha@host:porta/nome_do_banco
DB_URL = "postgresql://postgres:sua_senha@localhost:5432/postgres"

def run_pipeline():
    try:
        # 2. Leitura do arquivo CSV
        print("Lendo dados do CSV...")
        df = pd.read_csv('data/IOT-temp.csv')

        # 3. Processamento Simples (Opcional, mas bom para o pipeline)
        # Convertendo a coluna de data para o formato datetime do Pandas
        df['noted_date'] = pd.to_datetime(df['noted_date'], dayfirst=True)

        # 4. Conexão com o PostgreSQL via SQLAlchemy
        engine = create_engine(DB_URL)

        # 5. Inserção dos dados no Banco de Dados
        print("Enviando dados para o PostgreSQL (isso pode levar alguns segundos)...")
        df.to_sql('temperature_readings', engine, if_exists='replace', index=False)
        
        print("✅ Pipeline executado com sucesso! Dados inseridos na tabela 'temperature_readings'.")

    except Exception as e:
        print(f"❌ Erro ao executar o pipeline: {e}")

if __name__ == "__main__":
    run_pipeline()
