# Pipeline de Dados IoT - Disruptive Architectures 🌡️

Projeto de processamento e visualização de dados IoT desenvolvido para a faculdade.

## Tecnologias
- **Python**: Processamento com Pandas e SQLAlchemy.
- **Docker**: Banco de Dados PostgreSQL em container.
- **Streamlit**: Dashboard interativo com Plotly.

## Estrutura de Pastas
- `/src`: Scripts de ETL e Dashboard.
- `/data`: Base de dados original (Kaggle).
- `/docs`: Scripts SQL para criação de Views.

## Como Rodar
1. Inicie o container Docker do PostgreSQL.
2. Ative o ambiente virtual e instale as dependências: `pip install -r requirements.txt`.
3. Execute o pipeline: `python src/pipeline.py`.
4. Inicie o dashboard: `streamlit run src/dashboard.py`.

## SQL Views
O projeto utiliza 3 views principais: `avg_temp_por_dispositivo`, `leituras_por_hora` e `temp_max_min_por_dia` para extrair insights térmicos.

