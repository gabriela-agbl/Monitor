from src import agente


def test_usa_regra_quando_modelo_falha(monkeypatch):
    def falhar(falha):
        raise ConnectionError("sem modelo")

    monkeypatch.setattr(agente, "chamar_modelo", falhar)
    texto, origem = agente.sugerir_causa({"mensagem": "Timeout na origem"})
    assert origem == "regra"
    assert "origem" in texto