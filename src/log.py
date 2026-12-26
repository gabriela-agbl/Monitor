import logging
import sys
import time
from logging.handlers import RotatingFileHandler

from src.config import RAIZ


def executar_etapa(nome: str, funcao):
    (RAIZ / "logs").mkdir(exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
        handlers=[
            RotatingFileHandler(
                RAIZ / "logs" / "app.log",
                maxBytes=1_000_000, backupCount=3, encoding="utf-8",
            ),
            logging.StreamHandler(),
        ],
    )
    log = logging.getLogger(nome)
    inicio = time.perf_counter()
    log.info("Início | argumentos=%s", sys.argv[1:])
    try:
        funcao(log)
    except Exception:
        log.exception("Falha na etapa")
        sys.exit(1)
    log.info("Fim | duração=%.2fs", time.perf_counter() - inicio)