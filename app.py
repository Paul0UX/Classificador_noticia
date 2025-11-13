import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv

# Carrega chave da API do arquivo .env (sem mostrar na interface)
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Inicializa cliente OpenAI
client = OpenAI(api_key=api_key)

# Título
st.title("📰 Classificador de Gênero de Notícias")

st.write("Digite um trecho de notícia e descubra a que tipo de gênero ela pertence (Política, Esportes, Economia, Tecnologia, Saúde, Cultura, Ciência, Entretenimento, Mundo, Outros).")

# Campo de texto
texto = st.text_area("Digite o trecho da notícia:")

# Botão
if st.button("Enviar"):
    if texto.strip():
        with st.spinner("Classificando..."):
            prompt = f"""
            Classifique o gênero do seguinte texto de notícia como uma das categorias:
            Política, Esportes, Economia, Tecnologia, Saúde, Cultura, Ciência, Entretenimento, Mundo ou Outros.

            Texto: "{texto}"

            Responda apenas com o nome da categoria.
            """

            resposta = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=[
                    {"role": "system", "content": "Você é um classificador de gênero de notícias."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0
            )

            categoria = resposta.choices[0].message.content.strip()
            st.success(f"**Categoria identificada:** {categoria}")
    else:
        st.warning("Por favor, digite um texto antes de enviar.")
