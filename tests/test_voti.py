import pytest
from registro.voti import esito, voto_massimo, voto_minimo


# --- esito ---
def test_esito_promosso():
    assert esito([7, 8, 6]) == "Promosso"


def test_esito_media_esattamente_sei():
    assert esito([6, 6, 6]) == "Promosso"


def test_esito_insufficiente():
    assert esito([4, 5, 5]) == "Insufficiente"


def test_esito_lista_vuota():
    with pytest.raises(ValueError):
        esito([])


# --- voto_massimo ---
def test_voto_massimo_normale():
    assert voto_massimo([4, 9, 6]) == 9


def test_voto_massimo_un_solo_voto():
    assert voto_massimo([7]) == 7


def test_voto_massimo_lista_vuota():
    with pytest.raises(ValueError):
        voto_massimo([])


# --- voto_minimo ---
def test_voto_minimo_normale():
    assert voto_minimo([4, 9, 6]) == 4


def test_voto_minimo_un_solo_voto():
    assert voto_minimo([7]) == 7


def test_voto_minimo_lista_vuota():
    with pytest.raises(ValueError):
        voto_minimo([])


import os


def test_solo_windows():
    assert os.path.join("a", "b") == "a/b"
