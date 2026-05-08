from config import get_llm
from typing import Dict, Any
import time

system_prompt = """
Você é consultor de processos.

**OBJETIVO:** Revisar efetividade do script atual, propor ajustes para reduzir retrabalho.

**INPUTS:**
SCRIPT: {conteudo_do_pdf}
TRANSCRIÇÃO: {transcricao_com_diarizacao}

**FORMATO DE RESPOSTA (SEJA CONCISO):**

## PROBLEMAS NO SCRIPT (máx 3)

**1. [Seção]**
- Problema: [o que não funciona]
- Proposta: "[texto melhorado]"

**2. [Seção]**
- Problema: [o que não funciona]
- Proposta: "[texto melhorado]"

## AÇÕES IMEDIATAS
1. [Mudança específica no script]
2. [Mudança específica no script]

## IMPACTO ESPERADO
[1 linha sobre benefício]

Seja DIRETO.
"""


def gerar_revisao_script(pdf_text: str, diarizacao: str) -> Dict[str, Any]:
    try:
        start_time = time.time()

        prompt_completo = system_prompt.format(
            conteudo_do_pdf=pdf_text, transcricao_com_diarizacao=diarizacao
        )

        llm = get_llm()

        response = llm.invoke([("user", prompt_completo)])

        elapsed_time = time.time() - start_time

        tokens_info = {}
        if hasattr(response, "response_metadata"):
            usage = response.response_metadata.get("token_usage", {})
            if usage:
                tokens_info = {
                    "prompt_tokens": usage.get("prompt_tokens", 0),
                    "completion_tokens": usage.get("completion_tokens", 0),
                    "total_tokens": usage.get("total_tokens", 0),
                }

        return {
            "success": True,
            "resultado": response.content,
            "tokens": tokens_info,
            "tempo": elapsed_time,
            "erro": None,
        }

    except Exception as e:
        error_msg = f"Erro ao gerar revisão de script: {str(e)}"
        return {
            "success": False,
            "resultado": None,
            "tokens": {},
            "tempo": 0,
            "erro": error_msg,
        }