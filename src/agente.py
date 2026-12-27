import logging

from langfuse import get_client
from ollama import Client

from src import config  # noqa: F401  (carrega o .env)

MODELO = "llama3.2:3b"
log = logging.getLogger("agente")

def sugerir_por_regra(mensagem: str) -> str:
    texto = mensagem.lower()
    if "timeout" in texto:
        return "Verificar a disponibilidade da origem."
    if "em uso" in texto:
        return "Verificar se o arquivo está aberto por outro processo."
    return "Verificar o log completo do job."

def chamar_modelo(falha: dict) -> str:
    pergunta = (
        f"Job: {falha['job']}. Etapa: {falha['etapa']}. Erro: {falha['mensagem']}. "
        "Sugira em uma frase, em português, o que verificar."
    )
    with get_client().start_as_current_observation(
        as_type="generation", name="sugerir_causa", model=MODELO, input=pergunta
    ) as geracao:
        resposta = Client(timeout=120).chat(
            model=MODELO, messages=[{"role": "user", "content": pergunta}]
        )
        texto = resposta.message.content.strip()
        geracao.update(output=texto)
    return texto

def sugerir_causa(falha: dict) -> tuple[str, str]:
    try:
        texto = chamar_modelo(falha)
        if texto:
            return texto, "modelo"
        log.warning("Modelo devolveu resposta vazia")
    except Exception as erro:  # noqa: BLE001  (fallback intencional)
        log.warning("Modelo falhou (%s: %s)", type(erro).__name__, erro)
    return sugerir_por_regra(falha["mensagem"]), "regra"