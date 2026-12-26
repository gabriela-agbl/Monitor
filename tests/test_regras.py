import sys

import pytest

from src.arquivos import obter_data
from src.consolidacao import consolidar


def test_consolidar_conta_por_job():
    falhas = [{"job": "a"}, {"job": "b"}, {"job": "a"}]
    assert consolidar(falhas) == {"a": 2, "b": 1}

def test_consolidar_sem_falhas():
    assert consolidar([]) == {}

def test_data_invalida(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["script", "26-12-2026"])
    with pytest.raises(ValueError, match="AAAA-MM-DD"):
        obter_data()