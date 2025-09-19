# pip install streamlit openai
import streamlit as st
from openai import OpenAI

# Crie uma conta na openai.com e gere sua chave de API
modelo = OpenAI(api_key="sua-chave-aqui")

st.write("### ChatBot com IA")

user_message = st.chat_input("Digite sua mensagem:")

if "messages" not in st.session_state:
    st.session_state.messages = []

if user_message:
    st.session_state.messages.append({"role": "user", "content": user_message})
    response_ia = modelo.chat.completions.create(
        messages=st.session_state.messages,
        model="gpt-4o",
    ).choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": response_ia})

for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])