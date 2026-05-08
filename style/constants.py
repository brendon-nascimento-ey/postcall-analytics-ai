"""
Constantes do Sistema de Estilo

Este módulo centraliza TODAS as constantes de design:
- Cores oficiais
- Medidas (border-radius, padding, margins)
- Tipografia
- Breakpoints

IMPORTANTE: Estes valores são IMUTÁVEIS e seguem o guia oficial de identidade visual.
NUNCA modifique sem aprovação da equipe de design.

Versão: 1.0.0
Data: 9 de janeiro de 2026
"""

# ==============================================================================
# CORES OFICIAIS
# ==============================================================================
# Fonte: GUIA DE LAYOUT - BS.pdf
# NUNCA modifique estes valores sem aprovação oficial

# Cores primárias
BS_RED_PRIMARY = "#CC092F"  # Vermelho principal - Botões, CTAs, destaques
BS_MAGENTA_HOVER = "#B1125C"  # Magenta - Hover e degradês

# Cores de texto
BS_TEXT = "#2D3748"  # Texto principal (títulos, corpo)
BS_MUTED = "#718096"  # Texto secundário (legendas, rodapé)

# Cores de fundo
BS_BG_SOFT = "#F7FAFC"  # Fundos suaves (cards, tabelas)
BS_BORDER_SOFT = "#EDF2F7"  # Bordas suaves
BS_WHITE = "#FFFFFF"  # Fundo base, texto em elementos coloridos

# ==============================================================================
# MEDIDAS - BORDER RADIUS
# ==============================================================================

BS_RADIUS_MD = "12px"  # Border radius principal (botões, containers)
BS_RADIUS_SM = "10px"  # Border radius inputs
BS_RADIUS_CARD = "8px"  # Border radius info-cards
BS_RADIUS_HEADER = "14px"  # Border radius header

# ==============================================================================
# MEDIDAS - PADDING E MARGIN
# ==============================================================================

# Padding do report-paper
REPORT_PAPER_PADDING = "30px 45px"

# Padding do info-card
INFO_CARD_PADDING = "15px 20px"

# Padding do header
HEADER_PADDING_DESKTOP = "40px 20px"
HEADER_PADDING_MOBILE = "30px 15px"

# Margins
SECTION_MARGIN_TOP = "30px"
SECTION_MARGIN_BOTTOM = "12px"

# ==============================================================================
# TIPOGRAFIA
# ==============================================================================

# Fonte padrão
FONT_FAMILY = "'Segoe UI', sans-serif"

# Tamanhos de fonte
FONT_SIZE_HEADER_TITLE = "28px"
FONT_SIZE_HEADER_SUBTITLE = "16px"
FONT_SIZE_DOC_TITLE = "24px"
FONT_SIZE_SECTION_TITLE = "18px"
FONT_SIZE_BODY = "16px"
FONT_SIZE_FOOTER = "12px"

# Pesos de fonte
FONT_WEIGHT_BOLD = "700"
FONT_WEIGHT_SEMIBOLD = "600"
FONT_WEIGHT_NORMAL = "400"

# Line height
LINE_HEIGHT_TIGHT = "1.2"
LINE_HEIGHT_NORMAL = "1.5"

# Letter spacing
LETTER_SPACING_SUBTITLE = "0.4px"

# ==============================================================================
# SOMBRAS (BOX-SHADOW)
# ==============================================================================

SHADOW_HEADER = "0 4px 15px rgba(204, 9, 47, 0.20)"
SHADOW_REPORT_PAPER = "0 4px 6px -1px rgba(0, 0, 0, 0.10)"
SHADOW_BUTTON_HOVER = "0 4px 10px rgba(204, 9, 47, 0.25)"

# ==============================================================================
# RESPONSIVIDADE
# ==============================================================================

# Breakpoints
BREAKPOINT_MOBILE = "768px"  # <= 768px é mobile/tablet

# Tamanhos de logo
LOGO_EXTENSO_MAX_WIDTH = "450px"
LOGO_CURTO_MAX_WIDTH = "280px"
LOGO_SIMPLES_MAX_WIDTH = "80px"

# ==============================================================================
# TRANSIÇÕES E ANIMAÇÕES
# ==============================================================================

TRANSITION_FAST = "0.15s ease"
TRANSITION_NORMAL = "0.2s ease"
TRANSITION_SLOW = "0.3s ease"

# Transição completa de botão
BUTTON_TRANSITION = "background-color 0.2s ease, transform 0.15s ease, box-shadow 0.2s ease"

# ==============================================================================
# ACESSIBILIDADE
# ==============================================================================

# Contraste mínimo (WCAG AA)
MIN_CONTRAST_NORMAL = 4.5  # Para texto normal
MIN_CONTRAST_LARGE = 3.0  # Para texto grande (>= 18px)

# Outline para foco
FOCUS_OUTLINE = "3px solid rgba(204, 9, 47, 0.35)"
FOCUS_OUTLINE_OFFSET = "2px"

# ==============================================================================
# DEGRADÊS AUTORIZADOS
# ==============================================================================

# Degradê do header (ÚNICO autorizado)
GRADIENT_HEADER = f"linear-gradient(135deg, {BS_RED_PRIMARY} 0%, {BS_MAGENTA_HOVER} 100%)"

# ==============================================================================
# UTILITÁRIOS
# ==============================================================================


def get_all_colors() -> dict:
    """
    Retorna dicionário com todas as cores oficiais.

    Returns:
        dict: Dicionário com nome e valor hex de cada cor
    """
    return {
        "BS_RED_PRIMARY": BS_RED_PRIMARY,
        "BS_MAGENTA_HOVER": BS_MAGENTA_HOVER,
        "BS_TEXT": BS_TEXT,
        "BS_MUTED": BS_MUTED,
        "BS_BG_SOFT": BS_BG_SOFT,
        "BS_BORDER_SOFT": BS_BORDER_SOFT,
        "BS_WHITE": BS_WHITE,
    }


def get_css_variables() -> str:
    """
    Gera CSS com variáveis CSS customizadas.

    Returns:
        str: CSS com :root variables
    """
    return f"""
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
    """


# ==============================================================================
# VALIDAÇÃO
# ==============================================================================

# Lista de cores oficiais (para validação)
OFFICIAL_COLORS_HEX = [
    BS_RED_PRIMARY,
    BS_MAGENTA_HOVER,
    BS_TEXT,
    BS_MUTED,
    BS_BG_SOFT,
    BS_BORDER_SOFT,
    BS_WHITE,
]


def is_official_color(hex_color: str) -> bool:
    """
    Verifica se uma cor hex é oficial.

    Args:
        hex_color: Cor em formato hex (ex: "#CC092F")

    Returns:
        bool: True se for cor oficial, False caso contrário
    """
    return hex_color.upper() in [c.upper() for c in OFFICIAL_COLORS_HEX]