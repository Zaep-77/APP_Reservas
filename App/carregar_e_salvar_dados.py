import json
import streamlit as st




def carregar_dados():
    try:
        with open("reservas.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Erro ao carregar os dados. O arquivo está corrompido.")
        return []
    
def salvar_dados():
    with open("reservas.json", "w") as f:
        json.dump(reservas, f)

reservas = carregar_dados()