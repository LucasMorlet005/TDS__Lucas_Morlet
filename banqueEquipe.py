import pandas as pd
from equipe import Equipe
from tkinter import messagebox

class BanqueEquipes :
    def __init__(self, fichier) :
        self.banqueEquipe: list[Equipe] = []

        # passer les equipes d'un csv à un framework
        equipeDF = pd.read_csv(fichier)

        # mettre les equipes comme objet Equipe
        # du dataframe à la liste
        for index, row in equipeDF.iterrows() :
            id = row['id']
            nom = row['nom']
            categorie = row['categorie']
            nbTournoi = row['nbTournoi']
            victoire = row["victoire"]
            defaite = row["defaite"]
            nulle = row["nulle"]
            pointsPour = row["pointsPour"]
            pointsContre = row["pointsContre"]
            participants = row.iloc[9:].dropna().tolist()
            
            equipeEnCours = Equipe(id, nom, categorie, participants,nbTournoi, victoire,defaite,nulle,pointsPour,pointsContre)
            
            self.banqueEquipe.append(equipeEnCours)



        #Fonction permettant de retrouver un participant avec son nom
    def rechercherEquipeNom(self,nom):
        for equipe in self.banqueEquipe:
            if nom == equipe.nom:
              return equipe
        else:
            return None

        #Fonction pour créer une nouvelle équipe
    def creerEquipe(self,id,nom,categorie,participants):
        equipe = Equipe(id,nom,categorie,participants,0,0,0,0,0,0)
        return equipe

    
