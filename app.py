import streamlit as st
import google.generativeai as genai
import os

st.set_page_config(page_title="Mi IA de por vida")
st.title("🤖 Chatbot con Gemini (Gratis)")

# Streamlit Cloud buscará esto en su propia caja fuerte de secretos
if "Google" in st.secrets:
    api_key = st.secrets["Google"]
else:
    st.error("Falta la clave API en los secretos de Streamlit.")
    st.stop()

genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-2.0-flash')

pregunta = st.text_input("Hazme una pregunta:")

if st.button("Enviar"):
    if pregunta:
        with st.spinner("Pensando..."):
            try:
                response = model.generate_content(pregunta)
                st.write(response.text)
            except Exception as e:
                st.error(f"Error: {e}")
