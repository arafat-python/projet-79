import outils79
borne = outils79.Borne("A1", 22)

print(borne.brancher(11))
print(borne)

rapide = outils79.BorneRapide("B2", 150, "lonity")
print(rapide.brancher(120))
print(rapide)

parking = outils79.Borne("C3", 100)
demandes = [500, 50, 11]
for demande in demandes:
    try:
        print(parking.brancher(demande))
    except outils79.BorneOccupee:
        print("borne deja prise")
    except outils79.PuissanceRefusee:
        print("trop de puissance demandee")


print(outils79.cout(22, 45))
print(outils79.cout(50, 0))


outils79.sauver_bornes("bornes79.txt", [borne, rapide])

for borne in outils79.charger_bornes("bornes79.txt"):
    print(borne)
