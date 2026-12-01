import customtkinter as ctk
import tkinter as tk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from PIL import Image, ImageTk
from BanqueDeParticipant import BanqueDeParticipant
from tkinter import messagebox




class page_creer_equipe(ctk.CTkFrame):
        def __init__ (self, master=None , controlleur= None, categorie = None, nom = None ):
                super().__init__(master)
                self.categorie = categorie
                self.master = master
                self.nom = nom
                self.controlleur = controlleur 
                self.selection = []
                self.participants = [participant for participant in self.controlleur.mes_participants.banqueParticipant if participant.categorie == self.categorie and participant.equipe == "AucuneEquipe"] # la liste des categories pour la combobox des categories
                self.nom_entree = tk.StringVar()
                self.show_page()
                      



        def show_page(self):
                self.frame_page = ctk.CTkFrame(self, width = 768 , height = 432, fg_color = "white")
                self.frame_page.place(x=0 , y=0 )

                #Le logo en haut a gauche
                image_pil = Image.open("images/logo.jpg")
                self.bg_image = ctk.CTkImage(light_image=image_pil, dark_image=image_pil, size=(84, 72))
                self.label_logo = ctk.CTkLabel(self.frame_page, text="", image = self.bg_image )
                self.label_logo.place(relx=0.05, rely=0.05)


             
                
                        #titre de la page
                self.label_titre_page = ctk.CTkLabel(self.frame_page, text ="Créer une équipe-  Choisir les joueurs",text_color="black" , font=("Arial",30 ,"bold"))
                self.label_titre_page.place(relx =0.53 ,rely =  0.13 , anchor = "center")

                                #Nom de l'équipe
                self.label_titre_page = ctk.CTkLabel(self.frame_page, text ="Équipe "+self.nom,text_color="black" , font=("Arial",30 ,"bold"))
                self.label_titre_page.place(relx =0.55 ,rely =  0.2 , anchor = "center")

                        
                        
                                                #########CRÉER UN NOUVEAU JOUEUR ###############
                        #label "choisir le nom"
                self.label_ecrire_nom= ctk.CTkLabel(self.frame_page, text ="Nouveau Participant:",text_color="black" , font=("Arial",17 ,"bold"),  height = 35 , width= 175)
                self.label_ecrire_nom.place(relx =0.19 ,rely =  0.7 , anchor = "center")

                self.entry_nom = ctk.CTkEntry(self.frame_page , placeholder_text= "écrire le nom" , textvariable = self.nom_entree)
                self.entry_nom.place(relx =0.4 ,rely =  0.71 ,anchor = "center")
                self.bouton_creer_nouveau_participant = ctk.CTkButton(self.frame_page,text="Créer",width=50, command=self.creer_participant)
                self.bouton_creer_nouveau_participant.place(relx=0.54, rely=0.7,anchor = "center")

                                                ##############CHOISIR PARMIS LES PARTICIPANTS DÉJÀ EXISTANTS ############
                        #Label pour dire que ce sont les particpants existants
                self.label_participant_existant = self.label_participant = ctk.CTkLabel(self.frame_page,text="Participants\n Existants",text_color="black",font=("Arial", 14, "bold"))
                self.label_participant_existant.place(relx=0.2, rely=0.4, anchor = "center")
                        #Bouton qui ajoute le particpant à la liste interactive des particpants et qui l'enlève à la combobox
                self.bouton_ajouter_participant = ctk.CTkButton(self.frame_page,text = "Ajouter" , command = self.ajouter_participant)
                self.bouton_ajouter_participant.place(relx = 0.6, rely = 0.4, anchor = "center")
                        #Combobox des participants existants qui ne sont pas dans la liste interactive de partipants
                self.combobox_particpants_existants = ctk.CTkComboBox(self.frame_page)
                self.actualiser_combobox_participants()
                self.combobox_particpants_existants.place(relx = 0.4, rely = 0.4, anchor = "center")


                                                #############LISTE INTERACTIVE DES PARTICIPANTS CHOISIS ###############
                        #label pour dire que c'est la liste des participants
                self.label_participant = ctk.CTkLabel(self.frame_page,text="Participants\nde l'équipe",text_color="black",font=("Arial", 14, "bold"))
                self.label_participant.place(relx=0.85, rely=0.25,anchor = "center")
                        #Label pour dire le nombre de participants de l'équipe
                self.nb_participants = ctk.CTkLabel(self.frame_page,text="(" + str(len(self.selection)) +")",text_color="black",font=("Arial", 14, "bold"))
                self.nb_participants.place(relx=0.92, rely=0.25,anchor = "center")
                        # Le frame où les participants seronts 
                self.frame_interactif = ctk.CTkScrollableFrame(self.frame_page,width=170,height=190)
                self.frame_interactif.place(relx=0.85, rely=0.55,anchor = "center")


                #bouton pour retourner à l'accueil
                from accueil import Accueil
                self.button_accueil = ctk.CTkButton(self.frame_page, text = "Aller à l'ACCUEIL" , command = lambda: self.controlleur.changer_page( Accueil) , fg_color= "blue" , width=140, height=28)
                self.button_accueil.place(relx = 0.15 ,rely = 0.85, anchor = "center")



                # bouton pour actualiser l'équipe 
                button_aller_page_participant = ctk.CTkButton(self.frame_page, text="Mettre à jour l'équipe", command= self.actualiser_equipe, fg_color= "blue" , width=140, height=28)
                button_aller_page_participant.place(relx = 0.8, rely = 0.85, anchor = "center")


        def creer_participant(self):
                nom =self.nom_entree.get()
                banqueNoms = [participant.nom for participant in self.controlleur.mes_participants.banqueParticipant]

                if len(nom) >20:
                        messagebox.showerror("erreur","Votre nom doit faire moins de 20 caractères")
                        return 0
                
                if(nom in banqueNoms):
                        messagebox.showerror("erreur","Ce nom existe déjà")
                        return 0

                if(nom == ""):
                        messagebox.showerror("erreur","Tu dois entrer un nom !")
                        return 0

                for caractere in nom:
                        if  caractere == "|": 
                                messagebox.showerror("erreur","Nom du participant invalide, le caractère ' | ' interdits")
                                return 
                if nom.isdigit():
                        #on vérifie si l'utilsiateur a mis au moins une lettre ou un symbole, pour ne pas qu'il y ait d'erreurs plus tard
                        messagebox.showerror("ERREUR","Ton nom doit contenir au moins une lettre ou un symbole")
                        return


                id = self.controlleur.mes_participants.banqueParticipant[-1].id +1
                self.controlleur.mes_participants.creerParticipant(id,nom,self.categorie ,self.controlleur.mes_participants.banqueParticipant)
                nouveau_participant = self.controlleur.mes_participants.rechercherParticipantNom(nom)
                self.participants.append(nouveau_participant)
                self.selection.append(nouveau_participant)
                self.nom_entree.set("")
                self.actualiser_scrollable_frame()
                self.actualiser_combobox_participants()
                self.label_nb_participant()


                
                ###### Fonction qui mets à jour le frame intéractif, c'est le meme code que celui que Damien
                ###### avait utilisé, mais expliqué et avec mes variables
        def actualiser_scrollable_frame(self):

                        #On détruit tous les anciens widgets
                for widget in self.frame_interactif.winfo_children():
                        widget.destroy()

                        #Pour tous les participants dans la sélection, on crée un frame composé 
                        #d'un label et d'un bouton pour supprimer le joueur de la sélection.
                        #Ici il n'y a pas de self avant le nom des variables pour ne pas écraser
                        #celles d'avant à chaque itération
                for participant in self.selection:
                        nouveau_participant = next((participant1 for participant1 in self.selection),None)
                        
                        if nouveau_participant is None:
                                continue

                                #On créer le frame pour chacun des particpants
                        frame_particpant = ctk.CTkFrame(self.frame_interactif)
                        frame_particpant.pack(fill="x", pady=2)


                                #Le label pour chaque nom de particpant
                        label_par_participant = ctk.CTkLabel(frame_particpant,text=participant.nom,width=105).pack(side="left")
                                #Le bouton pour retirer chaque participant
                        bouton_retirer_particpant=  ctk.CTkButton(frame_particpant,text="X",width=24,command=lambda p=participant : self.retirer_participant(p)).pack(side="right")



        def retirer_participant(self, participant):
                self.selection.remove(participant)
                self.actualiser_scrollable_frame()
                self.actualiser_combobox_participants()
                self.label_nb_participant()
                


        def actualiser_combobox_participants(self):
                nouvelle_liste = [participant.nom for participant in self.participants if participant not in self.selection]
                self.combobox_particpants_existants.configure(values = nouvelle_liste or ["Aucun joueur"])

                if nouvelle_liste:
                        self.combobox_particpants_existants.set(nouvelle_liste[0])
                else:
                        self.combobox_particpants_existants.set("Aucun joueur")


        def ajouter_participant(self):
                participant = self.controlleur.mes_participants.rechercherParticipantNom(self.combobox_particpants_existants.get())

                if participant is not None:
                        self.selection.append(participant)

                        self.actualiser_combobox_participants()
                        self.actualiser_scrollable_frame()
                        self.label_nb_participant()

        def actualiser_equipe(self):

                if len(self.selection) < 2:
                        messagebox.showerror("erreur","Votre équipe doit être composé d'au moins 2 participants")
                        return 0
                if len(self.selection) > 16:
                        messagebox.showerror("erreur","Votre équipe doit être composé d'au plus 15 participants")
                        return 0
                if self.nom.isdigit():
                        messagebox.showerror("ERREUR","Ton nom doit contenir au moins une lettre ou un symbole")
                        return

                for participantchoisi in self.selection:
                        participant_a_modifier = (self.controlleur.mes_participants.rechercherParticipantNom(participantchoisi.nom))
                        participant_a_modifier.equipe = self.nom
                        print(participant_a_modifier.nom)
                        print(self.nom)

                liste_noms = [participant.nom for participant in self.selection]
                id = len(self.controlleur.mes_equipes.banqueEquipe)+1
                nouvelle_equipe = self.controlleur.mes_equipes.creerEquipe(id,self.nom,self.categorie,liste_noms)
                self.controlleur.mes_equipes.banqueEquipe.append(nouvelle_equipe)
                # retourner à l'accueil
                from accueil import Accueil
                self.controlleur.changer_page( Accueil)


        def label_nb_participant(self):
                self.nb_participants.configure(text ="(" + str(len(self.selection)) +")")