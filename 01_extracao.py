from src.arquivos import obter_data, salvar_json
from src.extracao import extrair
from src.log import executar_etapa


def main(log):
    data = obter_data()
    falhas = extrair(data)
    if not falhas:
        log.warning("Nenhuma falha encontrada em %s", data)
    salvar_json(data, "falhas.json", falhas)
    log.info("%d falhas extraídas", len(falhas))

executar_etapa("extracao", main)