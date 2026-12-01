class Participant :
    def __init__(self, id, nom, categorie,equipe, nbTournoi=0, victoire=0, victoireEquipe = 0, defaite=0, nulle=0, pointsPour=0, pointsContre=0):
        self.id = id
        self.nom = nom
        self.categorie = categorie
        self.equipe = equipe

        self.nbTournoi = int(nbTournoi)
        self.fiche = [int(float(victoire)), int(float(defaite)), int(float(nulle)), int(float(victoireEquipe))] #victoire, défaite, égalité
        self.points = [int(float(pointsPour)), int(float(pointsContre))] # points pour, point contre

    def calculerDifferenciel(self) :
        # le différentiel est la différence entre les points pour et les points contre
        return int(self.points[0]) - int(self.points[1])

    def calculerPourcentageVictoire(self) :

        if self.fiche[0] == 0 and self.fiche[1] == 0 and self.fiche[2] == 0:
            return 0
        # une victoire vaut 2 points, une égalité 1 et une défaite aucun.
        # le pourcentage de victoire est le ratio de points sur
        # la possibilité totale de points (2 par  matchs)

        return round((100 * (self.fiche[0] * 2 + self.fiche[2]) / (2 * (self.fiche[0] + self.fiche[1] + self.fiche[2]))), 1)

    def __str__(self) :
        return f"{self.nom} : {self.calculerPourcentageVictoire()} % de victoire."