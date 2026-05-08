import base64
from datetime import datetime
from pathlib import Path

import streamlit as st

# Importa constantes centralizadas
from .constants import (
    BS_BORDER_SOFT,
    BS_BG_SOFT,
    BS_MAGENTA_HOVER,
    BS_MUTED,
    BS_RADIUS_MD,
    BS_RED_PRIMARY,
    BS_TEXT,
    BS_WHITE,
)

# Diretórios base (resolve paths independentemente do cwd do Streamlit)
# Suporta dois cenários comuns:
# - layout na raiz do projeto:    /style/streamlit_style.py + /assets
# - layout dentro de projects/:    /projects/layout/style/streamlit_style.py + /assets em algum nível acima
_THIS_FILE = Path(__file__).resolve()
_BASE_DIR = None
for _p in _THIS_FILE.parents:
    if (_p / "assets").exists():
        _BASE_DIR = _p
        break
if _BASE_DIR is None:
    _BASE_DIR = _THIS_FILE.parent.parent  # fallback
_ASSETS_DIR = _BASE_DIR / "assets"


def init_page_config(title: str = "Agente"):
    """
    Configuração inicial da página Streamlit com favicon e layout wide.
    IMPORTANTE: deve ser chamado antes de qualquer outro comando Streamlit.
    """
    # Em apps maiores (multi-página / supervisor), o set_page_config pode já ter sido chamado.
    # Nesse caso, tentar chamar novamente gera exceção. Tornamos esta função idempotente.
    if st.session_state.get("_bs_page_configured", False):
        return

    # Favicon: usa ícone branco (escudo simples) - funciona bem em qualquer background da aba
    icon_path = _ASSETS_DIR / "LOGO BS" / "LOGO BS - BRANCA" / "icone.png"
    config_kwargs = {
        "page_title": title,
        "layout": "wide",
        "initial_sidebar_state": "collapsed",
    }
    if icon_path.exists():
        config_kwargs["page_icon"] = str(icon_path)

    try:
        st.set_page_config(**config_kwargs)
    except Exception:
        # Streamlit levanta erro se:
        # - set_page_config for chamado mais de uma vez; ou
        # - houver qualquer comando st.* antes dele na página.
        # Nesses cenários, seguimos sem reconfigurar a página.
        pass
    finally:
        st.session_state["_bs_page_configured"] = True


def apply_style():
    """
    Aplica o estilo visual padrão para páginas Streamlit.
    Inclui CSS customizado para botões, containers, títulos e fontes.
    """
    st.markdown(
        f"""
        <style>
        :root {{
            --bs-red-primary: {BS_RED_PRIMARY};
            --bs-magenta-hover: {BS_MAGENTA_HOVER};
            --bs-text: {BS_TEXT};
            --bs-muted: {BS_MUTED};
            --bs-bg-soft: {BS_BG_SOFT};
            --bs-border-soft: {BS_BORDER_SOFT};
            --bs-white: {BS_WHITE};
            --bs-radius-md: {BS_RADIUS_MD};
        }}

        /* Configuração geral do container */
        .block-container {{
            padding-top: 1rem;
            max-width: 1200px;
        }}

        /* Papel de relatório */
        .report-paper {{
            background-color: var(--bs-white);
            border-radius: var(--bs-radius-md);
            padding: 30px 45px;
            color: var(--bs-text);
            font-family: 'Segoe UI', sans-serif;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.10);
            margin-top: 10px;
        }}

        /* Título do documento */
        .doc-title {{
            font-size: 24px;
            font-weight: 700;
            color: var(--bs-red-primary);
            margin-bottom: 20px;
            border-bottom: 2px solid var(--bs-border-soft);
            padding-bottom: 10px;
        }}

        /* Títulos de seção */
        .section-title {{
            display: block;
            font-size: 18px;
            font-weight: 700;
            color: var(--bs-red-primary);
            margin-top: 30px;
            margin-bottom: 12px;
            border-left: 4px solid var(--bs-red-primary);
            padding-left: 12px;
        }}

        /* Cards informativos */
        .info-card {{
            background-color: var(--bs-bg-soft);
            border-left: 4px solid var(--bs-red-primary);
            padding: 15px 20px;
            border-radius: 8px;
            margin: 15px 0;
            color: var(--bs-text);
        }}

        /* Tabelas */
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
            border-radius: var(--bs-radius-md);
            overflow: hidden;
        }}
        th {{
            background-color: var(--bs-bg-soft);
            padding: 12px;
            border: 1px solid var(--bs-border-soft);
            text-align: left;
            font-weight: 600;
            color: var(--bs-text);
        }}
        td {{
            padding: 10px;
            border: 1px solid var(--bs-border-soft);
        }}

        /* Botão padrão (retângulo com cantos arredondados) */
        .stButton > button, .stDownloadButton > button {{
            background-color: var(--bs-red-primary) !important;
            color: white !important;
            border-radius: var(--bs-radius-md) !important;
            border: none !important;
            font-weight: 600 !important;
            transition: background-color 0.2s ease, transform 0.15s ease, box-shadow 0.2s ease;
            padding: 0.55rem 1.5rem;
        }}
        .stButton > button:hover, .stDownloadButton > button:hover {{
            background-color: var(--bs-magenta-hover) !important;
            color: white !important;
            transform: translateY(-1px);
            box-shadow: 0 4px 10px rgba(204, 9, 47, 0.25);
        }}
        .stButton > button:focus-visible, .stDownloadButton > button:focus-visible {{
            outline: 3px solid rgba(204, 9, 47, 0.35) !important;
            outline-offset: 2px;
        }}

        /* Inputs - borda suave + foco no vermelho */
        div[data-baseweb="input"] > div {{
            border-radius: 10px;
        }}
        div[data-baseweb="input"] input:focus {{
            outline: none !important;
        }}

        /* Spinner */
        .stSpinner > div {{
            border-color: var(--bs-red-primary) transparent transparent transparent !important;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def get_base64_img(path: str):
    """Auxiliar para converter imagem em base64"""
    p = Path(path)
    if p.exists():
        with open(p, "rb") as f:
            return base64.b64encode(f.read()).decode()
    return None


def build_institutional_header(
    title: str = "Agente de IA",
    subtitle: str = "Sistema Inteligente",
    vertical_icon_path: str = None,
):
    """
    Constrói o cabeçalho institucional responsivo com logo e degradê.
    
    Nota: Usa ícone branco (icone + nome extenso.png) pois o background
    é vermelho/degradê. Para áreas brancas, use ícones de LOGO BS - VERMELHA/.
    
    Args:
        title: Título principal do header
        subtitle: Subtítulo/descrição
        vertical_icon_path: Caminho para o ícone da vertical (opcional)
    """
    # Header com background vermelho/degradê: usa logo branco para contraste adequado
    icon_branco_path = str(_ASSETS_DIR / "LOGO BS" / "LOGO BS - BRANCA" / "icone + nome extenso.png")

    b64_logo_branco = get_base64_img(icon_branco_path)
    b64_vertical_icon = get_base64_img(vertical_icon_path) if vertical_icon_path else None

    st.markdown(
        f"""
        <style>
        .header-container {{
            background: linear-gradient(135deg, {BS_RED_PRIMARY} 0%, {BS_MAGENTA_HOVER} 100%);
            color: white;
            padding: 20px 20px;
            border-radius: 14px;
            margin-bottom: 30px;
            text-align: center;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            box-shadow: 0 4px 15px rgba(204, 9, 47, 0.20);
        }}
        .logo-display {{ 
            max-width: 250px; 
            width: 100%; 
            height: auto; 
            margin-bottom: 10px;
        }}
        .header-title-container {{
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 15px;
            margin: 10px 0 0 0;
        }}
        .vertical-icon {{
            width: 200px;
            height: 200px;
            object-fit: contain;
        }}
        .header-title {{
            margin: 0;
            font-size: 22px;
            font-weight: 700;
            line-height: 1.2;
        }}
        .header-subtitle {{
            margin-top: 12px;
            font-size: 15px;
            opacity: 0.92;
            font-weight: 400;
            letter-spacing: 0.4px;
        }}
        @media (max-width: 768px) {{
            .header-container {{ padding: 20px 15px; }}
            .logo-display {{ max-width: 180px; }}
            .vertical-icon {{ width: 45px; height: 45px; }}
            .header-title {{ font-size: 20px; }}
            .header-subtitle {{ font-size: 14px; }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )

    header_html = '<div class="header-container">'

    if b64_logo_branco:
        header_html += (
            f'<img src="data:image/png;base64,{b64_logo_branco}" class="logo-display" '
            f'alt="">'
        )

    # Container do título com ícone da vertical
    header_html += '<div class="header-title-container">'
    if b64_vertical_icon:
        header_html += (
            f'<img src="data:image/png;base64,{b64_vertical_icon}" class="vertical-icon" '
            f'alt="Ícone da vertical">'
        )
    header_html += f'<h1 class="header-title">{title}</h1>'
    header_html += '</div>'
    
    header_html += f'<p class="header-subtitle">{subtitle}</p>'
    header_html += "</div>"

    st.markdown(header_html, unsafe_allow_html=True)


def build_footer():
    """Rodapé padrão"""
    st.markdown("---")
    st.markdown(
        f"""
        <div style="text-align: center; color: {BS_MUTED}; font-size: 12px; padding: 20px;">
            <p>HUB GenAI - {datetime.now().year}</p>
            <p>Sistema gerido pela equipe de IA Generativa.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )