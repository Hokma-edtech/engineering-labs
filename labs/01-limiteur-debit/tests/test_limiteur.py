import pytest


class Horloge:
    def __init__(self):
        self.t = 1000.0

    def __call__(self):
        return self.t


def test_rafale_puis_refus(lab):
    m, h = lab("limiteur"), Horloge()
    s = m.SeauDeJetons(3, 1, horloge=h)
    assert [s.autoriser() for _ in range(4)] == [True, True, True, False]


def test_remplissage_continu_et_plafond(lab):
    m, h = lab("limiteur"), Horloge()
    s = m.SeauDeJetons(2, 0.5, horloge=h)
    s.autoriser(); s.autoriser()
    h.t += 1                    # 0,5 jeton : pas assez
    assert not s.autoriser()
    h.t += 1                    # 1 jeton
    assert s.autoriser()
    h.t += 3600                 # longue pause : jamais plus que la capacité
    assert [s.autoriser() for _ in range(3)] == [True, True, False]


def test_refus_ne_consomme_rien(lab):
    m, h = lab("limiteur"), Horloge()
    s = m.SeauDeJetons(5, 1, horloge=h)
    assert s.autoriser(4)
    assert not s.autoriser(2)
    assert s.autoriser(1)


def test_attente(lab):
    m, h = lab("limiteur"), Horloge()
    s = m.SeauDeJetons(2, 4, horloge=h)
    assert s.attente() == 0
    s.autoriser(2)
    assert s.attente(1) == pytest.approx(0.25)
    h.t += 0.25
    assert s.autoriser()


def test_cout_invalide(lab):
    m = lab("limiteur")
    s = m.SeauDeJetons(2, 1, horloge=Horloge())
    with pytest.raises(ValueError):
        s.autoriser(3)


def test_pas_de_derive_sur_beaucoup_de_petits_pas(lab):
    m, h = lab("limiteur"), Horloge()
    s = m.SeauDeJetons(1, 10, horloge=h)
    s.autoriser()
    for _ in range(10):
        h.t += 0.01
        s.attente()             # appels intermédiaires sans consommation
    assert s.autoriser()
