from types import SimpleNamespace

import pytest
import requests

from src import notificacao


def simular(monkeypatch, *resultados):
    fila = list(resultados)
    chamadas = []

    def post_falso(url, **kwargs):
        chamadas.append(url)
        item = fila.pop(0)
        if isinstance(item, Exception):
            raise item
        return SimpleNamespace(status_code=item, ok=item < 400)

    monkeypatch.setenv("DISCORD_WEBHOOK_URL", "https://teste.invalid/hook")
    monkeypatch.setattr(notificacao.requests, "post", post_falso)
    monkeypatch.setattr(notificacao.time, "sleep", lambda segundos: None)
    return chamadas

def test_tenta_de_novo_apos_timeout(monkeypatch):
    chamadas = simular(monkeypatch, requests.Timeout(), 204)
    notificacao.enviar_discord("oi")
    assert len(chamadas) == 2

def test_desiste_apos_tres_erros_500(monkeypatch):
    chamadas = simular(monkeypatch, 500, 500, 500)
    with pytest.raises(notificacao.FalhaEnvio):
        notificacao.enviar_discord("oi")
    assert len(chamadas) == 3

def test_nao_repete_erro_404(monkeypatch):
    chamadas = simular(monkeypatch, 404)
    with pytest.raises(notificacao.FalhaEnvio):
        notificacao.enviar_discord("oi")
    assert len(chamadas) == 1