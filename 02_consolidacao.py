from src.arquivos import ler_json, obter_data, salvar_json
from src.consolidacao import consolidar
from src.log import executar_etapa


def main(log):
    data = obter_data()
    resumo = consolidar(ler_json(data, "falhas.json"))
    salvar_json(data, "resumo.json", resumo)
    log.info("%d jobs com falha", len(resumo))

executar_etapa("consolidacao", main)