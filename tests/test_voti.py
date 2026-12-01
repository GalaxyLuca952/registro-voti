import pytest
from registro.voti import esito, voto_massimo, voto_minimo


# --- esito ---
def test_esito_promosso():
    assert esito([7, 8, 6]) == "Promosso"


def test_esito_media_esattamente_sei():
    assert esito([6, 6, 6]) == "Promosso"


import os

def test_percorso():
    assert os.path.join("a", "b") == "a/b"