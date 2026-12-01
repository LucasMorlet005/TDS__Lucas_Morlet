import customtkinter as ctk
import tkinter as tk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from PIL import Image, ImageTk
from matplotlib.figure import Figure






class Page_Visualiser_Participants_Equipe(ctk.CTkFrame):
    def __init__ (self, master=None , controlleur= None , equipe = None):
            super().__init__(master)
            self.master = master
            self.controlleur = controlleur 
            self.equipe = equipe
            self.graphiquePointsParticipant = True
            self.graphiquePointsEquipe = True
            self.typeGraphique = "pie"
            self.couleurs_participants = {}  # Dictionnaire {nom_participant: couleur}
            self.show_page()
            
    


    def show_page(self):
        self.frame_page = ctk.CTkFrame(self, width = 768 , height = 432, fg_color = "white")
        self.frame_page.place(x=0 , y=0 )


            #Le logo en haut à gauche
        image_pil = Image.open("images/logo.jpg")
        self.bg_image = ctk.CTkImage(light_image=image_pil, dark_image=image_pil, size=(84, 72))
        self.label_logo = ctk.CTkLabel(self.frame_page, text="", image = self.bg_image )
        self.label_logo.place(relx=0.05, rely=0.05)

            #Label pour le nom De l'équipe
        self.label_titre_page = ctk.CTkLabel(self.frame_page, text = self.equipe.nom ,text_color="#00ffff", font=("Arial", 28, "bold"))
        self.label_titre_page.place(relx =0.5 ,rely =  0.1 , anchor = "center")

            #Label pour sa categorie
        self.label_nom_equipe = ctk.CTkLabel(self.frame_page, text = self.equipe.categorie ,text_color="#f3c17d", font=("Arial", 28, "bold"))
        self.label_nom_equipe.place(relx =0.5 ,rely =  0.17 , anchor = "center")

        
        self.frame_joueurs = ctk.CTkFrame(self.frame_page, width = 220 , height = 250, fg_color = "white")
        self.frame_joueurs.place(relx =0.025 ,rely =  0.3 )


        self.label_joueur = ctk.CTkLabel(self.frame_page, text = "Participants" ,text_color="#21a4a4", font=("Arial", 28, "bold"))
        self.label_joueur.place(relx =0.2 ,rely =  0.25, anchor = "center" )
        self.afficher_participants()

            #Graphique points par membre
        self.changer_graphique()

            #bouton pour changer de graphique
        self.button_accueil = ctk.CTkButton(self.frame_page, text = "Changer de Graphique" , command = self.changer_graphique , fg_color= "blue" , width=140, height=28)
        self.button_accueil.place(relx = 0.75 ,rely = 0.9, anchor = "center")
       

            #bouton pour retourner à l'accueil
        from accueil import Accueil
        self.button_accueil = ctk.CTkButton(self.frame_page, text = "Aller à l'ACCUEIL" , command = lambda: self.controlleur.changer_page( Accueil) , fg_color= "blue" , width=140, height=28)
        self.button_accueil.place(relx = 0.15 ,rely = 0.93, anchor = "center")

        
           #bouton pour voir les statistique de l'équipe choisi
        self.button_accueil = ctk.CTkButton(self.frame_page, text = "Voir les statistique\n du l'équipe choisie" , command = lambda: self.voir_statistiques_equipe(), fg_color= "green")
        self.button_accueil.place(relx = 0.5 ,rely = 0.93 ,anchor = "center")





    def voir_statistiques_equipe(self):
            from Page_visualiser_equipe import page_visualiser_equipe
            self.controlleur.changer_page(page_visualiser_equipe, equipe = self.equipe)


                                          
    def afficher_participants(self):

            palette = [ "#e6194b", "#3cb44b", "#4363d8", "#f58231", "#911eb4", "#008080", "#e6beff", "#9a6324",
                         "#800000", "#808000", "#000075", "#f032e6", "#469990", "#dcbeff", "#aa6e28", "#42d4f4"]

            nb_participant = 1
            for participant in self.equipe.participants:
                # Attribuer une couleur unique et la sauvegarder dans le dictionnaire
                couleur = palette[nb_participant-1]
                self.couleurs_participants[participant] = couleur
                if nb_participant < 9:
                            #Le label pour chaque nom de particpant
                            #S'il y a moins de 9 participants, on fait juste une rangé
                    label_par_participant = ctk.CTkLabel(self.frame_joueurs,text=participant,width=120,text_color="white", font=("Arial", 12, "bold"), bg_color= couleur)
                    label_par_participant.grid(row=nb_participant,column=1,padx=8,pady=2,sticky="w")
                else:
                    #S'il y a plus de 8 participants, on place les noms sur la 2e rangée
                    label_par_participant = ctk.CTkLabel(self.frame_joueurs,text=participant,width=105,text_color="white", font=("Arial", 12, "bold"),bg_color= couleur)
                    label_par_participant.grid(row=(nb_participant-8),column=2,padx=8,pady=2,sticky="w")
                nb_participant += 1

            if nb_participant < 9:
                 self.frame_joueurs.place(relx =0.1 ,rely =  0.3 )

    def dessiner_graphique(self):
        # 1. Nettoyer les anciens éléments s'ils existent
        if hasattr(self, "canvas_widget") and self.canvas_widget is not None:
            self.canvas_widget.destroy()
            self.canvas_widget = None

        if hasattr(self, "label_pas_points") and self.label_pas_points is not None:
            self.label_pas_points.destroy()
            self.label_pas_points = None

        self.liste_noms = []
        self.liste_points = []
        self.liste_couleurs = []

        # Récupérer les données selon le type
    
        titre = "Points par participant"
        message_vide = "Les participants n'ont pas\n de points personnels"
        for nom in self.equipe.participants:
            participant = self.controlleur.mes_participants.rechercherParticipantNom(nom)
            points = participant.points[0]
            if points != 0:
                self.liste_points.append(points)
                self.liste_noms.append(participant.nom[:2])
                self.liste_couleurs.append(self.couleurs_participants.get(nom))


        # Afficher le graphique ou le message 
        if self.liste_points:
            if self.typeGraphique == "pie":
                taille = (4, 2)
            else:
                taille = (4, 2)
            figure = Figure(figsize=taille, dpi=100)
            figure_canvas = FigureCanvasTkAgg(figure, self)
            axes = figure.add_subplot()

            if self.typeGraphique == "pie": 
                axes.pie(self.liste_points,colors=self.liste_couleurs)
                axes.set_title(titre)
             
            else:
                    #On ne prends que la liste des 10 premières valeurs pour ne pas avoir de bug d'affichage
                axes.bar(range(len(self.liste_points)), self.liste_points, color=self.liste_couleurs)
                axes.set_xticks([])
                axes.set_title(titre)
                axes.set_ylabel("Points")
            figure.tight_layout()

            self.canvas_widget = figure_canvas.get_tk_widget()
            self.canvas_widget.place(relx=0.8, rely=0.6, anchor="center")
        else:
            self.label_pas_points = ctk.CTkLabel(
                self.frame_page,
                text=message_vide,
                text_color="#21a4a4",
                font=("Arial", 22, "bold")
            )
            self.label_pas_points.place(relx=0.75, rely=0.6, anchor="center")


    def changer_graphique(self):
        if self.typeGraphique == "bar":
            self.typeGraphique = "pie"
        else:
            self.typeGraphique = "bar"

        self.dessiner_graphique()