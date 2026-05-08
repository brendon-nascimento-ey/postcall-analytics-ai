"""
Funções auxiliares para processamento de áudio, PDF e análises
"""
import tempfile
import os
import streamlit as st
from PyPDF2 import PdfReader
from config import get_llm
from langchain_core.prompts import ChatPromptTemplate
from utils.diarizacao import transcrever_audio
from utils.diarizacao import system_prompt

def process_audio_file(audio_file):
  """
  Processa upload de áudio e realiza transcrição

  Args:
      audio_file: Arquivo de áudio do Streamlit file_uploader

  Returns:
      bool: True se processou com sucesso, False caso contrário
  """
  with st.spinner("Transcrevendo com Whisper API... Aguarde alguns instantes."):
    try:
      # Save uploaded file to temp location
      with tempfile.NamedTemporaryFile(
          delete=False,
          suffix=os.path.splitext(audio_file.name)[1],
      ) as tmp_file:
        tmp_file.write(audio_file.getvalue())
        tmp_path = tmp_file.name

      # Transcrever usando Whisper API
      resultado = transcrever_audio(tmp_path, audio_file.name)

      # Clean up temp file
      os.unlink(tmp_path)

      # Verificar resultado
      if resultado["sucesso"]:
        # Store transcription in session state
        st.session_state.audio_transcription = resultado["transcricao"]
        st.session_state.audio_filename = audio_file.name
        # Automatically trigger diarization
        st.session_state.diarization_processing = True
        return True
      else:
        st.error(f"Erro ao transcrever áudio: {resultado['erro']}")
        return False

    except Exception as e:
      st.error(f"Erro ao processar áudio: {str(e)}")
      return False

def run_diarization(transcription):
  """
  Executa diarização da transcrição usando LLM

  Args:
      transcription: Texto transcrito

  Returns:
      str: Texto diarizado ou None se houver erro
  """
  try:
    # Initialize LLM
    llm = get_llm()

    # Use prompt from format_speakers_with_gpt.py
    prompt_template = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("user", "Transcrição:\n{transcription}"),
        ]
    )

    # Create chain and invoke
    chain = prompt_template | llm
    response = chain.invoke({"transcription": transcription})

    return response.content

  except Exception as e:
    st.error(f"Erro na diarização: {str(e)}")
    return None

def process_pdf_file(pdf_file):
  """
  Processa upload de PDF e extrai texto

  Args:
      pdf_file: Arquivo PDF do Streamlit file_uploader

  Returns:
      dict: {'text': str, 'bytes': bytes, 'filename': str, 'size': int} ou None se erro
  """
  try:
    # Store PDF bytes and info
    pdf_bytes = pdf_file.getvalue()

    # Extract text from PDF
    pdf_reader = PdfReader(pdf_file)
    pdf_text = ""
    for page_num, page in enumerate(pdf_reader.pages, 1):
      pdf_text += f"\n--- Página {page_num} ---\n"
      pdf_text += page.extract_text()

    return {
        "text": pdf_text,
        "bytes": pdf_bytes,
        "filename": pdf_file.name,
        "size": pdf_file.size,
    }

  except Exception as e:
    st.error(f"Erro ao ler PDF: {str(e)}")
    return None

def initialize_session_state():
  """
  Inicializa todas as variáveis de session_state necessárias
  """
  default_states = {
      "audio_transcription": None,
      "pdf_text": None,
      "audio_filename": None,
      "pdf_filename": None,
      "pdf_bytes": None,
      "pdf_size": None,
      "diarization": None,
      "diarization_processing": False,
      "analise_aderencia": None,
      "analise_aderencia_processing": False,
      "revisao_script": None,
      "revisao_script_processing": False,
      "analise_sentimento": None,
      "analise_sentimento_processing": False,
      "analise_perfil_cpv": None,
      "analise_perfil_cpv_processing": False,
      "analises_progress": [],
      "audio_copied": False,
      "pdf_copied": False,
      "diarization_copied": False,
  }

  for key, default_value in default_states.items():
    if key not in st.session_state:
      st.session_state[key] = default_value