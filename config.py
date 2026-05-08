"""
Configuração centralizada para LLM (GPT-4o-mini) e Whisper no Azure OpenAI
"""

from langchain_openai import AzureChatOpenAI
from openai import AzureOpenAI
import httpx
from httpx import Timeout

import os

# =========================
# Configuração do LLM (Chat)
# =========================
def get_llm(temperature: float = 0):
    """
    Retorna um cliente AzureChatOpenAI para GPT-4o-mini
    """
    os.environ['OPENAI_API_KEY'] = ""
    return AzureChatOpenAI(
        api_key="",
        azure_endpoint="",
        openai_api_version="",
        deployment_name="gpt-4.1-mini",
        openai_api_type="azure",
        temperature=temperature,
        max_retries=3,
        timeout=30,
    )

# =========================
# Configuração do Whisper
# =========================
def get_whisper_client():
    """
    Retorna um cliente AzureOpenAI para Whisper
    """
    os.environ['OPENAI_API_KEY'] = ""
    return AzureOpenAI(
        api_key="",
        api_version="",
        azure_endpoint="",
        max_retries=3,
        timeout=30,
    )

# =========================
# Config extra para Whisper
# =========================
WHISPER_CONFIG = {
    "model": "whisper",  # Nome do deployment
    "language": "pt",
    "response_format": "verbose_json",
    "temperature": 0,
}