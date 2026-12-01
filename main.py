import math as math
import customtkinter
import customtkinter as ctk
import tkinter as tk 
import numpy as np
import matplotlib.pyplot as plt
from accueil import Accueil
from PIL import Image, ImageTk
from BanqueDeParticipant import BanqueDeParticipant
from Participant import Participant
import pandas as pd
from banqueEquipe import BanqueEquipes
from BanqueTournois import BanqueTournois


class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("768x432")
        self.title("TDS")  
        self.protocol("WM_DELETE_WINDOW", lambda: self.quit("listesParticipants.csv" ,"listeEquipes.csv" )) # le protocole pour la fermeture safe
        self.page_actuelle = None   # la page visible à l'écran
        self.mes_participants = BanqueDeParticipant("listesParticipants.csv")
        self.participant_actuel = None

        #créer la liste des équipes
        self.mes_equipes = BanqueEquipes("listeEquipes.csv")

        # Charger les tournois et leurs matchs depuis les fichiers CSV
        self.mes_tournois = BanqueTournois("tournois.csv", "matchs.csv")

        # Conserver le tournoi actuellement selectionne
        self.tournoi_actuel = None

        # Conserver les informations pendant la creation
        self.tournoi_en_creation = {}

        # Chemin du fichier des participants
        self.fichier_participants = "listesParticipants.csv"

        self.changer_page(Accueil)

    def changer_page(self, classe_nouvelle_page, *args, **kwargs):

        #détruire la page actuelle
        if self.page_actuelle is not None:
            self.page_actuelle.destroy()

        #créer la nouvelle page
        self.page_actuelle = classe_nouvelle_page(master = self, controlleur =self ,*args, **kwargs)
        self.page_actuelle.pack(fill="both", expand=True)


    def quit(self,fichier_participant , fichier_equipe):
           # Crée une liste de dictionnaires avec les attributs bruts dans l'ordre exact
        liste_dicts_participants = []
        for p in self.mes_participants.banqueParticipant:
            d = {
                "id": p.id,
                "nom": p.nom,
                "categorie": p.categorie,
                "equipe": p.equipe,
                "nbTournoi": p.nbTournoi,
                "victoire": p.fiche[0],
                "victoireEquipe" : p.fiche[3],
                "defaite": p.fiche[1],
                "nulle": p.fiche[2],
                "pointsPour": p.points[0],
                "pointsContre": p.points[1]
            }
            liste_dicts_participants.append(d)

        #  Crée le DataFrame à partir de cette liste
        df_modifie = pd.DataFrame(liste_dicts_participants)

        #  Réécrit le fichier 
        df_modifie.to_csv(fichier_participant, index=False, sep=",")

        # Crée une liste de dictionnaires avec les attributs bruts dans l'ordre exact
        liste_dicts_equipe = []
        for equipe in self.mes_equipes.banqueEquipe:
            d = {
                "id": equipe.id,
                "nom": equipe.nom,
                "categorie": equipe.categorie,
                "nbTournoi": equipe.nbTournoi,
                "victoire": equipe.fiche[0],    
                "defaite": equipe.fiche[1],     
                "nulle": equipe.fiche[2],       
                "pointsPour": equipe.points[0], 
                "pointsContre": equipe.points[1]
        
            }
            nbParticipants = 1
            for participant in equipe.participants:
                num_participant  = "participant" + str(nbParticipants)
                d[num_participant] = participant
                nbParticipants += 1
            liste_dicts_equipe.append(d)

        #  Crée le DataFrame à partir de cette liste
        df_modifie_equipe = pd.DataFrame(liste_dicts_equipe)

        #  Réécrit le fichier 
        df_modifie_equipe.to_csv(fichier_equipe, index=False, sep=",")






        plt.close('all')
        self.destroy()


if __name__ == "__main__":
    app = MainApp()
    app.mainloop()