from matematica import es_primo


def test_primos():
    assert es_primo(2)
    assert es_primo(7)


def test_no_primos():
    assert not es_primo(4)
    assert not es_primo(9)


def test_casos_borde():
    assert not es_primo(0)
    assert not es_primo(1)
    assert not es_primo(-5)