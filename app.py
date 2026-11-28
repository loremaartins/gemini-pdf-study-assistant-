import streamlit as st
from ai_service import extract_pdf_text, ask_gemini

st.set_page_config(page_title="Assistente de Estudos com IA", page_icon="🤖", layout="wide")

# Inicializa estados da sessão
if "messages" not in st.session_state:
    st.session_state.messages = []
if "pdf_text" not in st.session_state:
    st.session_state.pdf_text = ""
if "pdf_name" not in st.session_state:
    st.session_state.pdf_name = ""

# --- BARRA LATERAL ---
st.sidebar.header("⚙️ Configuração do Assistente")

# Tenta ler a chave dos Secrets do Streamlit; se não existir, pede na interface
default_key = st.secrets.get("GEMINI_API_KEY", "") if "GEMINI_API_KEY" in st.secrets else ""
api_key = st.sidebar.text_input(
    "🔑 Chave da API Gemini:",
    value=default_key,
    type="password",
    help="Crie sua chave gratuita em ://google.com"
)

st.sidebar.divider()

uploaded_pdf = st.sidebar.file_uploader("📄 Envie seu material de estudo (PDF):", type=["pdf"])

if uploaded_pdf is not None:
    if uploaded_pdf.name != st.session_state.pdf_name:
        with st.spinner("Lendo PDF..."):
            extracted = extract_pdf_text(uploaded_pdf)
            if not extracted.strip():
                st.sidebar.error("Não foi possível extrair texto deste PDF (pode ser uma imagem escaneada).")
            else:
                st.session_state.pdf_text = extracted
                st.session_state.pdf_name = uploaded_pdf.name
                st.session_state.messages = []
                st.sidebar.success(f"Arquivo '{uploaded_pdf.name}' carregado!")

if st.session_state.pdf_text:
    st.sidebar.caption(f"Caracteres extraídos: {len(st.session_state.pdf_text):,}")
    if st.sidebar.button("🗑️ Limpar Conversa"):
        st.session_state.messages = []
        st.rerun()

# --- ÁREA PRINCIPAL ---
st.title("🤖 Assistente de Estudos & Chat com PDF")
st.markdown("Envie uma apostila, artigo ou resumo em PDF na barra lateral e faça perguntas ou gere materiais de revisão com IA.")
st.divider()

if not st.session_state.pdf_text:
    st.info("👈 Comece inserindo sua **API Key do Gemini** e enviando um **arquivo PDF** na barra lateral.")
    st.stop()

# Botões de atalho para estudo rápido
st.subheader("⚡ Ações Rápidas sobre o PDF")
col1, col2 = st.columns(2)

quick_prompt = None
with col1:
    if st.button("📝 Resumir Principais Tópicos", use_container_width=True):
        quick_prompt = "Faça um resumo estruturado dos principais tópicos e conceitos abordados neste documento."

with col2:
    if st.button("🎯 Criar 5 Questões de Revisão", use_container_width=True):
        quick_prompt = "Crie 5 perguntas de múltipla escolha baseadas neste documento para eu testar meus conhecimentos, colocando o gabarito comentado no final."

st.divider()

# Exibe o histórico de mensagens
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Captura pergunta digitada ou clicada nos botões rápidos
user_input = st.chat_input("Faça uma pergunta sobre o PDF enviado...")
prompt_to_send = quick_prompt or user_input

if prompt_to_send:
    if not api_key.strip():
        st.warning("⚠️ Por favor, informe sua chave da API do Gemini na barra lateral para continuar.")
        st.stop()

    # Mostra pergunta do usuário na tela
    with st.chat_message("user"):
        st.markdown(prompt_to_send)

    # Gera resposta com o Gemini
    with st.chat_message("assistant"):
        with st.spinner("Consultando o documento..."):
            try:
                reply = ask_gemini(
                    api_key=api_key.strip(),
                    document_text=st.session_state.pdf_text,
                    user_question=prompt_to_send,
                    chat_history=st.session_state.messages
                )
                st.markdown(reply)

                # Salva no histórico apenas após sucesso
                st.session_state.messages.append({"role": "user", "content": prompt_to_send})
                st.session_state.messages.append({"role": "assistant", "content": reply})
            except Exception as e:
                st.error(f"Erro ao consultar a API do Gemini: {e}")
