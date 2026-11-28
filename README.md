# 🤖 Assistente de Estudos & Chat com PDF (Gemini AI)

[![Streamlit App](https://streamlit.io)](https://streamlit.app)
![Python](https://shields.io)
![Google Gemini](https://shields.io)

Aplicação web interativa que utiliza Inteligência Artificial Generativa (**Google Gemini**) para transformar apostilas, artigos e documentos em PDF em um ambiente de estudo conversacional, gerando resumos estruturados, respostas baseadas exclusivamente no texto enviado e questões de revisão.

🔗 **Acesse o aplicativo online:** [Assistente de Estudos & Chat com PDF](https://streamlit.app)

---

## ✨ Funcionalidades

- **Leitura e Indexação de PDFs:** Extrai o conteúdo textual página por página, mantendo a referência da página de origem para as respostas.
- **Chat Contextualizado com Histórico:** Interface estilo chat que mantém o contexto da conversa (`st.session_state`) e responde estritamente com base no documento fornecido, evitando alucinações.
- **Ações Rápidas de Estudo:**
  - 📝 **Resumir Principais Tópicos:** Gera uma síntese organizada dos pontos-chave do material.
  - 🎯 **Criar 5 Questões de Revisão:** Elabora perguntas de múltipla escolha com gabarito comentado para fixação do conteúdo.
- **Gerenciamento Seguro de Chave API:** Suporte nativo para `st.secrets` no Streamlit Cloud ou inserção direta da chave do Google AI Studio na barra lateral.

---

## 🛠️ Tecnologias Utilizadas

- **[Python](https://python.org)** — Linguagem principal
- **[Streamlit](https://streamlit.io)** — Construção da interface conversacional e hospedagem
- **[Google GenAI SDK](https://google.dev)** — Integração com o modelo `gemini-2.5-flash`
- **[PyPDF](https://readthedocs.io)** — Extração de texto de arquivos PDF

---

## 🚀 Como Executar Localmente

1. **Clone o repositório:**
   ```bash
   git clone https://github.com
   cd gemini-pdf-study-assistant
   ```

2. **Crie e ative um ambiente virtual (opcional, mas recomendado):**
   ```bash
   python -m venv venv
   # No Windows:
   venv\Scripts\activate
   # No Linux/macOS:
   source venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Execute a aplicação:**
   ```bash
   streamlit run app.py
   ```

5. **Configure sua API Key:**
   - Gere uma chave gratuita no [Google AI Studio](https://google.com) e insira diretamente na barra lateral do aplicativo ao abrir no navegador.

---

## 📂 Estrutura do Projeto

```text
gemini-pdf-study-assistant/
├── app.py              # Interface de chat, upload de PDF e gerenciamento de sessão
├── ai_service.py       # Extração de páginas do PDF e comunicação com a API Gemini
├── requirements.txt    # Dependências do projeto
└── README.md           # Documentação do repositório
```

---

## 👩‍💻 Autora

Desenvolvido por **Lorelayne Martins** — [GitHub](https://github.com)
