import pytest


def donnees(n=7):
    # deux éléments partagent la même date : l'id départage
    return [{"id": i, "cree_le": f"2026-11-{10 + i // 2:02d}T08:00:00Z"} for i in range(1, n + 1)]


def tout_parcourir(m, elems, taille):
    vus, curseur = [], None
    while True:
        items, curseur = m.page(elems, taille, curseur)
        vus += [e["id"] for e in items]
        if curseur is None:
            return vus


def test_parcours_complet_sans_doublon(lab):
    m = lab("pagination")
    ids = tout_parcourir(m, donnees(), 3)
    assert ids == [7, 6, 5, 4, 3, 2, 1]


def test_derniere_page_sans_curseur(lab):
    m = lab("pagination")
    items, suivant = m.page(donnees(3), 3)
    assert len(items) == 3 and suivant is None


def test_insertion_entre_deux_appels(lab):
    m = lab("pagination")
    elems = donnees()
    p1, c = m.page(elems, 3)
    elems.append({"id": 99, "cree_le": "2026-12-01T00:00:00Z"})     # plus récent que tout
    p2, _ = m.page(elems, 3, c)
    assert [e["id"] for e in p1] == [7, 6, 5] and [e["id"] for e in p2] == [4, 3, 2]


def test_curseur_opaque_et_controle(lab):
    m = lab("pagination")
    _, c = m.page(donnees(), 2)
    assert "cree_le" not in c and "2026" not in c
    with pytest.raises(ValueError):
        m.page(donnees(), 2, c[:-2] + ("A" if c[-2] != "A" else "B") + c[-1])
    with pytest.raises(ValueError):
        m.page(donnees(), 2, "pas-un-curseur")
