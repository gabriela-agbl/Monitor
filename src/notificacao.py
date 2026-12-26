import logging
import os
import time

import requests

from src import config  # noqa: F401  (carrega o .env)

log = logging.getLogger("notificacao")

class FalhaEnvio(Exception):
    pass

def enviar_discord(texto: str, tentativas: int = 3):
    url = os.getenv("DISCORD_WEBHOOK_URL")
    if not url:
        raise FalhaEnvio("DISCORD_WEBHOOK_URL não definida no .env")
    if len(texto) > 2000:  # limite do Discord
        texto = texto[:1980] + "\n(cortado)"

    for tentativa in range(1, tentativas + 1):
        try:
            resposta = requests.post(url, json={"content": texto}, timeout=10)
        except (requests.ConnectionError, requests.Timeout) as erro:
            motivo = type(erro).__name__  # a mensagem completa mostraria a URL
        except requests.RequestException as erro:
            raise FalhaEnvio(f"Requisição inválida: {type(erro).__name__}") from None
        else:
            if resposta.ok:
                return
            motivo = f"HTTP {resposta.status_code}"
            if resposta.status_code != 429 and resposta.status_code < 500:
                raise FalhaEnvio(f"{motivo}: confira o webhook")

        log.warning("Tentativa %d/%d falhou: %s", tentativa, tentativas, motivo)
        if tentativa < tentativas:
            time.sleep(2 ** tentativa)

    raise FalhaEnvio(f"Sem sucesso após {tentativas} tentativas: {motivo}")