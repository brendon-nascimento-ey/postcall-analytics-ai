import streamlit as st
from analises.analise_aderencia import gerar_analise_aderencia
from analises.revisao_script import gerar_revisao_script
from analises.analise_sentimento import gerar_analise_sentimento
from analises.perfil_cpv import gerar_analise_perfil_cpv
from utils.processing import (
    process_audio_file,
    run_diarization,
    process_pdf_file,
    initialize_session_state,
)

from utils.ui_components import (
    display_transcription,
    display_diarization,
    display_pdf_preview,
    display_pdf_text,
    show_analysis_requirements,
    display_analysis_progress,
)

from style.streamlit_style import (
    init_page_config, 
    apply_style, 
    build_institutional_header, 
    build_footer
)

from uuid import uuid4

def initialize_run_state():
    """Inicializa o estado de feedback para a sessão."""
    if "run_id" not in st.session_state:
        st.session_state["run_id"] = str(uuid4())
    
    if f"feedback_saved_{st.session_state['run_id']}" not in st.session_state:
        st.session_state[f"feedback_saved_{st.session_state['run_id']}"] = False

# =============================================================================
# FUNÇÕES DE UI
# =============================================================================

def render_analysis_tab(title: str, analysis_state_key: str, processing_state_key: str):
    # Título estilizado (padrão do time)
    st.markdown(f'<span class="section-title">{title}</span>', unsafe_allow_html=True)
    
    output = st.session_state.get(analysis_state_key)
    
    if st.session_state.get(processing_state_key):
        st.markdown('<div class="info-card">⏳ Gerando análise inteligente...</div>', unsafe_allow_html=True)

    if output:
        st.markdown(output)
    else:
        st.markdown('<div class="info-card">ℹ️ Gere as análises na primeira aba.</div>', unsafe_allow_html=True)

def build_page(is_authenticated: bool = True):

    init_page_config(title="Agente IA Pós-Venda")
    apply_style()

    st.markdown("<br>", unsafe_allow_html=True)
    build_institutional_header(
        title="Agente IA Pós-Venda",
        subtitle="Análises automatizadas de ligações de pós-venda",
    )

    # Initialize session state
    initialize_session_state()
    initialize_run_state()

    # Create tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        [
            "Upload & Processamento",
            "Análise de Aderência",
            "Revisão de Script",
            "Análise de Sentimento",
            "Perfil CPV",
        ]
    )

    with tab1:
        # 1. INTERFACE DE UPLOAD EM COLUNAS (Sem previews pesados)
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### 🎙️ Áudio")
            audio_file = st.file_uploader(
                "Upload Audio", 
                type=["mp3", "wav", "m4a", "ogg", "flac"],
                key="audio_uploader"
            )
            if audio_file:
                st.session_state.audio_filename = audio_file.name
                st.success(f"✅ Áudio pronto: {audio_file.name}")
            else:
                st.session_state.audio_filename = None

        with col2:
            st.markdown("### 📄 Documento")
            pdf_file = st.file_uploader("Upload PDF", type=["pdf"], key="pdf_uploader")
            if pdf_file:
                if st.session_state.get("pdf_filename") != pdf_file.name:
                    pdf_data = process_pdf_file(pdf_file)
                    if pdf_data:
                        st.session_state.pdf_text = pdf_data["text"]
                        st.session_state.pdf_filename = pdf_data["filename"]
                st.success(f"✅ PDF pronto: {pdf_file.name}")
            else:
                st.session_state.pdf_filename = None
                st.session_state.pdf_text = None

        st.divider()

        # 2. VALIDAÇÃO E BOTÃO ÚNICO
        pode_iniciar = audio_file is not None and pdf_file is not None

        if not pode_iniciar:
            show_analysis_requirements()

        if st.button(
            "🚀 Gerar Todas as Análises",
            key="generate_analyses",
            disabled=not pode_iniciar,
            use_container_width=True,
            type="primary",
        ):
            # Inicia nova rodada no Banco
            start_new_analysis_run()
            create_document_in_mongo()

            # Limpa estados de análises anteriores e diarização
            st.session_state.diarization = None
            st.session_state.analises_progress = []
            st.session_state.analise_aderencia = None
            st.session_state.revisao_script = None
            st.session_state.analise_sentimento = None
            st.session_state.analise_perfil_cpv = None

            # --- PROCESSAMENTO SEQUENCIAL (AQUI ONDE O BUG FOI RESOLVIDO) ---
            try:
                with st.status("Processando arquivos...", expanded=True) as status:
                    status.write("⏳ Transcrevendo áudio...")
                    if process_audio_file(audio_file):
                        
                        status.write("⏳ Realizando diarização (ajuste de vozes)...")
                        try:
                            # Tenta rodar a diarização
                            diarization_result = run_diarization(st.session_state.audio_transcription)
                            
                            if diarization_result:
                                st.session_state.diarization = diarization_result
                                
                                # Ativa os sinalizadores para as abas de análise começarem a trabalhar
                                st.session_state.analise_aderencia_processing = True
                                st.session_state.revisao_script_processing = True
                                st.session_state.analise_sentimento_processing = True
                                st.session_state.analise_perfil_cpv_processing = True
                                
                                status.update(label="✅ Processamento concluído!", state="complete")
                                st.rerun()
                            else:
                                status.update(label="❌ Erro na Diarização", state="error")
                                st.error("O serviço de diarização falhou. Tente novamente.")
                        
                        except Exception as e:
                            status.update(label="❌ Erro de Conexão", state="error")
                            st.error(f"Erro na diarização: {e}")
                    else:
                        status.update(label="❌ Erro na Transcrição", state="error")
                        st.error("Falha ao transcrever o áudio.")

            except Exception as global_e:
                # Se algo der errado, garante que os spinners de análise parem
                st.session_state.analise_aderencia_processing = False
                st.session_state.revisao_script_processing = False
                st.session_state.analise_sentimento_processing = False
                st.session_state.analise_perfil_cpv_processing = False
                st.error(f"Erro crítico: {global_e}")

        # Exibe progresso das análises (após o processamento de áudio/pdf)
        display_analysis_progress()

        # =====================================================================
        # PROCESSAMENTO DAS ANÁLISES
        # =====================================================================

        # Análise de Aderência
        if (
            st.session_state.analise_aderencia_processing
            and not st.session_state.analise_aderencia
        ):
            if "**Gerando Análise de Aderência...**" not in st.session_state.analises_progress:
                st.session_state.analises_progress.append("**Gerando Análise de Aderência...**")
                st.rerun()

            with st.spinner("Processando..."):
                resultado = gerar_analise_aderencia(
                    pdf_text=st.session_state.pdf_text,
                    diarizacao=st.session_state.diarization,
                )

                if resultado["success"]:
                    st.session_state.analise_aderencia = resultado["resultado"]
                    st.session_state.analise_aderencia_processing = False

                    save_analysis_to_mongo("analise_aderencia", resultado["resultado"])

                    st.session_state.analises_progress[-1] = (
                        f"**Análise de Aderência concluída** ({resultado['tempo']:.2f}s)"
                    )
                    st.rerun()
                else:
                    st.session_state.analise_aderencia_processing = False
                    st.session_state.analises_progress[-1] = (
                        f"**Análise de Aderência falhou:** {resultado['erro']}"
                    )
                    st.rerun()

        # Revisão de Script
        if (
            st.session_state.revisao_script_processing
            and not st.session_state.revisao_script
        ):
            if "**Gerando Revisão de Script...**" not in st.session_state.analises_progress:
                st.session_state.analises_progress.append("**Gerando Revisão de Script...**")
                st.rerun()

            with st.spinner("Processando..."):
                resultado = gerar_revisao_script(
                    pdf_text=st.session_state.pdf_text,
                    diarizacao=st.session_state.diarization,
                )

                if resultado["success"]:
                    st.session_state.revisao_script = resultado["resultado"]
                    st.session_state.revisao_script_processing = False

                    save_analysis_to_mongo("revisao_script", resultado["resultado"])

                    st.session_state.analises_progress[-1] = (
                        f"**Revisão de Script concluída** ({resultado['tempo']:.2f}s)"
                    )
                    st.rerun()
                else:
                    st.session_state.revisao_script_processing = False
                    st.session_state.analises_progress[-1] = (
                        f"**Revisão de Script falhou:** {resultado['erro']}"
                    )
                    st.rerun()

        # Análise de Sentimento
        if (
            st.session_state.analise_sentimento_processing
            and not st.session_state.analise_sentimento
        ):
            if "**Gerando Análise de Sentimento...**" not in st.session_state.analises_progress:
                st.session_state.analises_progress.append("**Gerando Análise de Sentimento...**")
                st.rerun()

            with st.spinner("Processando..."):
                resultado = gerar_analise_sentimento(
                    diarizacao=st.session_state.diarization
                )

                if resultado["success"]:
                    st.session_state.analise_sentimento = resultado["resultado"]
                    st.session_state.analise_sentimento_processing = False

                    save_analysis_to_mongo("analise_sentimento", resultado["resultado"])

                    st.session_state.analises_progress[-1] = (
                        f"**Análise de Sentimento concluída** ({resultado['tempo']:.2f}s)"
                    )
                    st.rerun()
                else:
                    st.session_state.analise_sentimento_processing = False
                    st.session_state.analises_progress[-1] = (
                        f"**Análise de Sentimento falhou:** {resultado['erro']}"
                    )
                    st.rerun()

        # Análise de Perfil CPV
        if (
            st.session_state.analise_perfil_cpv_processing
            and not st.session_state.analise_perfil_cpv
        ):
            if "**Gerando Análise de Perfil CPV...**" not in st.session_state.analises_progress:
                st.session_state.analises_progress.append("**Gerando Análise de Perfil CPV...**")
                st.rerun()

            with st.spinner("Processando..."):
                resultado = gerar_analise_perfil_cpv(
                    diarizacao=st.session_state.diarization
                )

                if resultado["success"]:
                    st.session_state.analise_perfil_cpv = resultado["resultado"]
                    st.session_state.analise_perfil_cpv_processing = False

                    save_analysis_to_mongo("perfil_cpv", resultado["resultado"])

                    st.session_state.analises_progress[-1] = (
                        f"**Análise de Perfil CPV concluída** ({resultado['tempo']:.2f}s)"
                    )
                    st.rerun()
                else:
                    st.session_state.analise_perfil_cpv_processing = False
                    st.session_state.analises_progress[-1] = (
                        f"**Análise de Perfil CPV falhou:** {resultado['erro']}"
                    )
                    st.rerun()

        # =====================================================================
        # FEEDBACK - Aparece quando todas as análises estão prontas
        # =====================================================================
        todas_prontas = all([
            st.session_state.get("analise_aderencia"),
            st.session_state.get("revisao_script"),
            st.session_state.get("analise_sentimento"),
            st.session_state.get("analise_perfil_cpv"),
        ])
        
        if todas_prontas:
            render_feedback_section()

    # =========================================================================
    # ABAS DE ANÁLISE
    # =========================================================================

    with tab2:
        render_analysis_tab(
            title="Análise de Aderência",
            analysis_state_key="analise_aderencia",
            processing_state_key="analise_aderencia_processing",
        )

    with tab3:
        render_analysis_tab(
            title="Revisão de Script",
            analysis_state_key="revisao_script",
            processing_state_key="revisao_script_processing",
        )

    with tab4:
        render_analysis_tab(
            title="Análise de Sentimento",
            analysis_state_key="analise_sentimento",
            processing_state_key="analise_sentimento_processing",
        )

    with tab5:
        render_analysis_tab(
            title="Perfil CPV (Cliente Pessoa Valiosa)",
            analysis_state_key="analise_perfil_cpv",
            processing_state_key="analise_perfil_cpv_processing",
        )

    build_footer()


if __name__ == "__main__":
    build_page()
