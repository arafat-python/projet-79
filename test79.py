import outils79


def test_borne_neuve_brancher_11():
    borne = outils79.Borne("A1", 22)
    assert borne.brancher(11) == 11


def test_borne_rapide_avec_texte():
    rapide = outils79.BorneRapide("B2", 150, "lonity")
    assert str(rapide) == "borne B2 - lonity - 150 kW "


def test_longueur_charger_bornes():
    borne = outils79.Borne("A1", 22)
    rapide = outils79.BorneRapide("B2", 150, "lonity")
    outils79.sauver_bornes("essai79.txt", [borne, rapide])
    assert (len(list(outils79.charger_bornes("essai79.txt")))) == 2
