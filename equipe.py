

    #classe d'équipe
class Equipe :
    def __init__(self, id, nom,categorie,participants, nbTournoi = 0,victoire=0, defaite=0, nulle=0, pointsPour=0, pointsContre=0):
        self.id = id
        self.nom = nom
        self.categorie = categorie
        self.nbTournoi = nbTournoi
        self.participants = participants
        self.fiche = [victoire, defaite, nulle] #victoire, défaite, égalité
        self.points = [pointsPour, pointsContre] # points pour, point contre

        #Fonction pour calculer le différentiel
    def calculerDifferenciel(self) :
            # le différentiel est la différence entre les points pour et les points contre
            return self.points[0] - self.points[1]

        #Fonction pour calculer le pourcentage de victoire
    def calculerPourcentageVictoire(self) :
        
                if self.fiche[0] == 0 and self.fiche[1] == 0 and self.fiche[2] == 0:
                    return 0
                # une victoire vaut 2 points, une égalité 1 et une défaite aucun.
                # le pourcentage de victoire est le ratio de points sur
                # la possibilité totale de points (2 par  matchs)
        
                return round((100 * (self.fiche[0] * 2 + self.fiche[2]) / (2 * (self.fiche[0] + self.fiche[1] + self.fiche[2]))), 1)

        #fonction qui mets à jour les points et victoires de tous les joueurs de l'équipe au besoin 
    def victoire(self,pointsPour,pointsContre):
          self.victoire +=1
          self.points[0] += pointsPour
          self.points[1] += pointsContre
          for participant in self.participants:
                participant.victoire +=1


            #fonction qui mets à jour les points et défaites de tous les joueurs de l'équipe au besoin 
    def defaite(self,pointsPour,pointsContre):
            self.defaite +=1
            self.points[0] += pointsPour
            self.points[1] += pointsContre
            for participant in self.participants:
                participant.defaite +=1
                
        #fonction qui mets à jour les points et égalités de tous les joueurs de l'équipe au besoin 
    def egalite(self,pointsPour,pointsContre):
            self.egalite +=1
            self.points[0] += pointsPour
            self.points[1] += pointsContre
            for participant in self.participants:
                participant.egalite +=1
    

   