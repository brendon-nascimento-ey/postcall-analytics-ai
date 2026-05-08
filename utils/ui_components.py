"""
Componentes de UI reutilizáveis para o Streamlit
"""
import streamlit as st
import base64

def display_transcription(transcription, filename):
  """
  Exibe transcrição em um expander com botão de cópia

  Args:
      transcription: Texto da transcrição
      filename: Nome do arquivo de áudio
  """
  with st.expander(f"🎤 Transcrição: {filename}", expanded=True):
    st.text_area(
        "Texto transcrito",
        transcription,
        height=200,
        disabled=True,
        key="audio_display",
    )

def display_diarization(diarization):
  """
  Exibe diarização em um expander com botão de cópia

  Args:
      diarization: Texto diarizado
  """
  with st.expander("Transcrição com diarização e correções", expanded=True):
    st.text_area(
        "Resultado da diarização",
        diarization,
        height=300,
        disabled=True,
        key="diarization_display",
    )

def display_pdf_preview(pdf_bytes, filename):
  """
  Exibe preview do PDF

  Args:
      pdf_bytes: Bytes do arquivo PDF
      filename: Nome do arquivo PDF
      size: Tamanho do arquivo em bytes
  """
  st.markdown(f"""
        <div class="info-card">
            📄 <b>PDF carregado:</b> {filename}
        </div>
    """, unsafe_allow_html=True)

  # Display PDF preview
  base64_pdf = base64.b64encode(pdf_bytes).decode("utf-8")
  pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="400" type="application/pdf"></iframe>'
  st.markdown(pdf_display, unsafe_allow_html=True)
  st.write("")  # Add spacing

def display_pdf_text(pdf_text, filename):
  """
  Exibe texto extraído do PDF em expander com botão de cópia

  Args:
      pdf_text: Texto extraído do PDF
      filename: Nome do arquivo PDF
  """
  with st.expander(f"PDF: {filename}", expanded=True):
    st.text_area(
        "Conteúdo do PDF",
        pdf_text,
        height=300,
        disabled=True,
        key="pdf_display",
    )

def show_analysis_requirements():
  """
  Mostra requisitos faltantes para iniciar análises
  """
  st.warning(
      "Faça o upload do áudio da ligação e do PDF com o script para gerar as análises"
  )

def display_analysis_progress():
  """
  Exibe container com progresso das análises
  """
  if (
      st.session_state.analise_aderencia_processing
      or st.session_state.revisao_script_processing
      or st.session_state.analise_sentimento_processing
      or st.session_state.analise_perfil_cpv_processing
      or st.session_state.analises_progress
  ):

    progress_container = st.container()
    with progress_container:
      st.divider()
      st.markdown('<span class="section-title">Progresso das Análises</span>', unsafe_allow_html=True)

      # Mostrar progresso salvo
      for item in st.session_state.analises_progress:
        st.markdown(item)