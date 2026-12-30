class BorneOccupee(ValueError):
    pass


class PuissanceRefusee(ValueError):
    pass


class Borne():
    
    def __init__(self, numero, puissance):
        self.numero = numero
        self.puissance = puissance
        self.occupee = False


    def brancher(self, demande):
        if self.occupee:
            raise BorneOccupee("borne occupee")
        elif demande > self.puissance:
            raise PuissanceRefusee("puissance refusee")
        else:
            self.occupee = True
            return demande

    def __str__(self):
        return (f"borne {self.numero} - {self.puissance} kW")


class BorneRapide(Borne):
    
    def __init__(self, numero, puissance, reseau):
        super(). __init__(numero, puissance)
        self.reseau = reseau


    def __str__(self):
        return (f"borne {self.numero} - {self.reseau} - {self.puissance} kW ")


def journaliser(fonction):
    def enveloppe(*valeurs):
        try:
            resultat = fonction(*valeurs)
            with open("journal79.txt", "a") as fichier:
                ligne = (f"ok {resultat}")
                fichier.write(ligne + "\n")
            return resultat
        except ValueError as erreur:
            with open("journal79.txt", "a") as fichier:
                ligne_2 = (f"refus {erreur}")
                fichier.write(ligne_2 + "\n")
            return None
    return enveloppe

@journaliser
def cout(puissance, duree):
    if duree <= 0:
        raise ValueError("duree invalide")
    else:
        resultat =(puissance * duree)/60
        return round(resultat, 2)


def sauver_bornes(nom_fichier, liste_bornes):
    with open(nom_fichier, "w") as fichier:
        for borne in liste_bornes:
            ligne = (f"{borne.numero}; {borne.puissance}")
            fichier.write(ligne + "\n")


def charger_bornes(nom_fichier):
    with open (nom_fichier, "r") as fichier:
        contenu = fichier.read()
        lignes = contenu.splitlines()
        for ligne in lignes:
            morceaux = ligne.split(";")
            numero = morceaux[0]
            puissance = int(morceaux[1])
            borne = Borne(numero, puissance)
            yield borne



    









    





    

    