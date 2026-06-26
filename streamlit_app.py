import streamlit as st
import pandas as pd
import numpy as np

st.title("Uber em Boa Vista")

DATE_COLUMN = "date/time"

# Upload do arquivo CSV
arquivo = st.file_uploader(
    "Selecione o arquivo CSV da Uber",
    type=["csv", "gz"]
)

# Função para carregar os dados
def load_data(arquivo, nrows):
    data = pd.read_csv(arquivo, nrows=nrows)

    # Coloca os nomes das colunas em minúsculas
    data.columns = [col.lower() for col in data.columns]

    # Converte a coluna de data, caso exista
    if DATE_COLUMN in data.columns:
        data[DATE_COLUMN] = pd.to_datetime(data[DATE_COLUMN])

    return data

# Verifica se o usuário enviou um arquivo
if arquivo is not None:

    data_load_state = st.text("Carregando dados...")

    data = load_data(arquivo, 10000)

    data_load_state.text("Dados carregados com sucesso!")

    st.subheader("Visualização dos dados")
    st.dataframe(data)

    st.subheader("Estatísticas")
    st.write(data.describe())

else:
    st.info("Faça o upload do arquivo **uber-raw-data-sep14.csv.gz** ou de outro arquivo CSV para iniciar.")
    
