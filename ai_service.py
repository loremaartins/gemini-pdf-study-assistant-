from pypdf import PdfReader
from google import genai
from google.genai import types

def extract_pdf_text(pdf_file) -> str:
    """Extrai o texto de todas as páginas de um arquivo PDF."""
    reader = PdfReader(pdf_file)
    pages_text = []
    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text()
        if text and text.strip():
            pages_text.append(f"--- Página {i} ---\n{text.strip()}")
    return "\n\n".join(pages_text)

def ask_gemini(api_key: str, document_text: str, user_question: str, chat_history: list) -> str:
    """Envia a pergunta do usuário junto com o conteúdo do PDF e o histórico para o Gemini."""
    client = genai.Client(api_key=api_key)

    system_instruction = (
        "Você é um assistente de estudos inteligente e didático. "
        "Responda às perguntas do usuário com base EXCLUSIVAMENTE no conteúdo do documento fornecido abaixo. "
        "Se a resposta não estiver no documento, informe claramente que o material enviado não contém essa informação. "
        "Sempre que possível, organize a resposta com tópicos claros e cite a página de referência.\n\n"
        f"CONTEÚDO DO DOCUMENTO:\n{document_text[:100000]}"
    )

    # Converte o histórico do Streamlit para o formato esperado pela SDK google-genai
    contents = []
    for msg in chat_history:
        role = "user" if msg["role"] == "user" else "model"
        contents.append(
            types.Content(
                role=role,
                parts=[types.Part.from_text(text=msg["content"])]
            )
        )

    # Adiciona a pergunta atual
    contents.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_question)]
        )
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.3,
        ),
    )

    return response.text
