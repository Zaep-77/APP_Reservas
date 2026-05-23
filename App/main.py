import streamlit as st
import pandas as pan
import plotly as pol
import os
import json

#FUNÇÃO PARA CARREGAR DADOS NA PLANILHA JSON
from carregar_e_salvar_dados import carregar_dados
from main import salvar_dados
    
reservas = carregar_dados()

aba1, aba2= st.tabs("Reservar", "Tabela")

#with aba1:
st.title("Pria")

st.sidebar.title("Menu ")

#entrada das informções: NOME, ESCALA,DIA DA SEMANA, TURNO

nome = st.text_input("Professor:").strip().lower()
escala = st.selectbox("Aula", ["primeira aula", "segunda aula", "terceira aula"
, "quarta aula", "quinta aula", "sexta aula"
])
dia_semana = st.selectbox("Semanas", ["segunda feira", "terça feira", "quarta feira", "quinta feira", "sexta feira"])
turno = st.selectbox("Turno", ["Manhã", "Tarde", "Noite"])

#BOTÃO PARA ADICIONAR NA TABELA
 
if st.button("Reservar:"):

    reservas.append({"nome": nome,"escala": escala, "Semana": dia_semana, "Turno": turno})
    
    salvar_dados()
    st.rerun()

st.dataframe(reservas)