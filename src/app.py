import streamlit as st
from services.blob_service import upload_image_to_blob
from services.credit_card_service import analyze_credit_card

st.set_page_config(page_title="Análise de Cartão", page_icon="💳")

st.title("Análise de Imagem de Cartão de Crédito 💳")

uploaded_file = st.file_uploader("Envie uma imagem do cartão", type=["jpg", "jpeg", "png"])

if uploaded_file:
    with st.spinner("Enviando imagem..."):
        blob_url = upload_image_to_blob(uploaded_file, uploaded_file.name)
        st.image(uploaded_file, caption="Imagem enviada", use_column_width=True)
    
    with st.spinner("Analisando..."):
        info = analyze_credit_card(blob_url)

    if info:
        st.success("✅ Cartão válido")
        for key, value in info.items():
            st.write(f"**{key}:** {value}")
    else:
        st.error("❌ Cartão inválido ou ilegível.")
