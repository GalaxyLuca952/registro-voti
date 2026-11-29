from registro.voti import voto_valido

def test_voto_valido():
    assert voto_valido(5)
    assert not voto_valido(11)