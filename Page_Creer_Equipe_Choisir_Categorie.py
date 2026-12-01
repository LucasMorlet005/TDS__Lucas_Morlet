import customtkinter as ctk
import tkinter as tk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from PIL import Image, ImageTk
from BanqueDeParticipant import BanqueDeParticipant
from tkinter import messagebox





class page_creer_equipe_choisir_categorie(ctk.CTkFrame):
        def __init__ (self, master=None , controlleur= None):
                super().__init__(master)
                self.master = master
                self.controlleur = controlleur 
                self.categories = list(set(p.categorie for p in self.controlleur.mes_participants.banqueParticipant)) # la liste des categories pour la combobox des categories
                        #variable qui est la valeur entrée dans la combobox de categories , mise ici pour que toutes les fonctions y ai accès
                self.recherche_categorie = tk.StringVar()
                self.show_page()




               #fonction pour mettre à jour la combobox de categories quand l'utilisateur tape la categorie
        def uptade_liste_categories(self , *args):
                        #mettre la liste de categories a jour selon ce que l'utilisateur a entré
                self.nouvelle_liste_categories= [ categorie for categorie in self.categories if self.recherche_categorie.get().lower() in categorie.lower() ]
                        #mettre à jour la combobox de categories
                self.combobox_ecrire_categorie.configure(values = self.nouvelle_liste_categories)
                      



        def show_page(self):
                self.frame_page = ctk.CTkFrame(self, width = 768 , height = 432, fg_color = "white")
                self.frame_page.place(x=0 , y=0 )

                        #Le logo en haut à gauche
                image_pil = Image.open("images/logo.jpg")
                self.bg_image = ctk.CTkImage(light_image=image_pil, dark_image=image_pil, size=(84, 72))
                self.label_logo = ctk.CTkLabel(self.frame_page, text="", image = self.bg_image )
                self.label_logo.place(relx=0.05, rely=0.05)

                
                        #titre de la page
                self.label_titre_page = ctk.CTkLabel(self.frame_page, text ="Choisi la catégorie et le nom",text_color="black" , font=("Arial",30 ,"bold"))
                self.label_titre_page.place(relx =0.55 ,rely =  0.13 , anchor = "center")

                        #label "choisir le nom"
                self.label_ecrire_nom= ctk.CTkLabel(self.frame_page, text ="NOM",text_color="black" , font=("Arial",17 ,"bold"))
                self.label_ecrire_nom.place(relx =0.4 ,rely =  0.4 , anchor = "center")

                        #La place pour que l'uilisateur puisse entrer son nom d'équipe
                self.entry_nom = ctk.CTkEntry(self.frame_page , placeholder_text= "écrire le nom",height = 35 , width= 175)
                self.entry_nom.place(relx =0.4 ,rely =  0.52 ,anchor = "center")


                        #label "choisir la catégorie"
                self.label_ecrire_categorie= ctk.CTkLabel(self.frame_page, text ="CATEGORIE",text_color="black" , font=("Arial",17 ,"bold"))
                self.label_ecrire_categorie.place(relx =0.7 ,rely =  0.4 , anchor = "center")

                        #combobox pour la recherche par la categorie
                        #apelle la fonction qui met à jour la combobox quand l'entrée de l'utilisateur est modifié
                self.recherche_categorie.trace_add("write", self.uptade_liste_categories) #non il ne faut pas mettre de parenthèse à self.uptade_liste_categories, demande pas pourquoi
                        #combobox des catégories 
                self.combobox_ecrire_categorie = ctk.CTkComboBox(self.frame_page, values = self.categories, variable = self.recherche_categorie , height = 35 , width= 175)
                self.combobox_ecrire_categorie.place(relx = 0.7, rely = 0.52, anchor = "center")



                        #bouton pour changer de page et choisir les jouers
                self.button_creer_participant = ctk.CTkButton(self.frame_page, text = "Choisir les joueurs" ,font=("Arial",25 ,"bold") ,   command = lambda: self.choisir_participants() , fg_color= "blue" , height = 35 , width= 175)
                self.button_creer_participant.place(relx = 0.5 ,rely = 0.75 , anchor = "center")


                        #bouton pour retourner à l'accueil
                from accueil import Accueil
                self.button_accueil = ctk.CTkButton(self.frame_page, text = "Aller à l'ACCUEIL" , command = lambda: self.controlleur.changer_page(Accueil) , fg_color= "blue" , width=140, height=28)
                self.button_accueil.place(relx = 0.15 ,rely = 0.85, anchor = "center")



                #Fonction qui s'assure que le nom et la catégorie est valide avant de changer de page
        def choisir_participants(self):

                categorie_choisi = self.recherche_categorie.get()
                nom =self.entry_nom.get()

                        #On s'assure que le nom de catégorie ne fasse pas plus de 20 caractères
                if len(categorie_choisi) >20:
                        messagebox.showerror("erreur","Votre categorie doit faire moins de 20 caractères")
                        return 0

                        #On s'assure que le nom de l'équipe ne fasse pas plus de 20 caractères
                if len(nom) >20:
                        messagebox.showerror("erreur","Votre nom doit faire moins de 20 caractères")
                        return 0
                      
                        #On s'assure que l'utilisateur a rentré un nom de catégorie
                if categorie_choisi == "":
                        messagebox.showerror("erreur","Vous devez entrer une categorie")
                        return 0

                        #On s'assure que le nom de l'équipe n'existe pas déjà
                for equipe in self.controlleur.mes_equipes.banqueEquipe:
                        if(nom == equipe.nom):
                                messagebox.showerror("erreur","Ce nom existe déjà")
                                return 0
                        #On s'assure que l'utilisateur a rentré un nom d'équipe
                if(nom == ""):
                        messagebox.showerror("erreur","Tu dois entrer un nom !")
                        return 0
                        #On s'assure que l'utilisateur n'a pas rentré "AucuneEquipe" comme nom d'équipe, car c'est comme cela que je 
                        # vérifie si le participant a une équipe ou non.
                if(nom == "AucuneEquipe"):
                        messagebox.showerror("erreur","Ton nom ne peut être AucuneEquipe!")
                        return 0

                        #On s'assure que l'utilisateur n'a pas rentré le caractère | dans son nom d'équipe, car c'est comme cela que
                        # j'affiche les équipes dans Page_Gerer_Tournois
                for caractere in nom:
                        if  caractere == "|": 
                                messagebox.showerror("erreur","Nom du tournois invalide, le caractère ' | ' est interdit")
                                return 
                
                
                        #Si tout ce passe bien on charge la classe de la page suivante et on change la page
                from Page_Creer_Equipe import page_creer_equipe
                self.controlleur.changer_page(page_creer_equipe, categorie = categorie_choisi, nom = nom)
            
                