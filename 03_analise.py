from langfuse import get_client

from src.agente import sugerir_causa
from src.arquivos import caminho, ler_json, obter_data
from src.log import executar_etapa


def main(log):
    data = obter_data()
    linhas = []
    try:
        for falha in ler_json(data, "falhas.json"):
            texto, origem = sugerir_causa(falha)
            linhas.append(f"- {falha['job']} [{origem}]: {texto}")
    finally:
        get_client().flush()
    caminho(data, "analise.txt").write_text("\n".join(linhas), encoding="utf-8")
    log.info("%d falhas analisadas", len(linhas))

executar_etapa("agente", main)