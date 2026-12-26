def consolidar(falhas: list[dict]) -> dict[str, int]:
    totais = {}
    for falha in falhas:
        totais[falha["job"]] = totais.get(falha["job"], 0) + 1
    return totais