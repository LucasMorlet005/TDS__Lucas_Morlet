import customtkinter as ctk
import tkinter as tk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from PIL import Image, ImageTk
from BanqueDeParticipant import BanqueDeParticipant
from tkinter import messagebox


class page_creer_equipe(ctk.CTkFrame):
        # Constructeur de la page pour créer une équipe et lui assigner des joueurs
        def __init__(self, master=None, controlleur=None, categorie=None, nom=None):
                super().__init__(master)
                self.categorie = categorie
                self.master = master
                self.nom = nom
                self.controlleur = controlleur 
                # Liste qui contiendra les objets participants sélectionnés pour l'équipe
                self.selection = []
                # On filtre les participants existants qui sont dans la bonne catégorie et qui n'ont pas encore d'équipe
                self.participants = [participant for participant in self.controlleur.mes_participants.banqueParticipant if participant.categorie == self.categorie and participant.equipe == "AucuneEquipe"]
                # Variable liée au champ de saisie pour le nom d'un nouveau joueur
                self.nom_entree = tk.StringVar()
                # On affiche l'interface de la page
                self.show_page()


        # Fonction qui construit et place tous les éléments graphiques de la page
        def show_page(self):
                # Frame principal blanc qui contient toute la page
                self.frame_page = ctk.CTkFrame(self, width=768, height=432, fg_color="white")
                self.frame_page.place(x=0, y=0)

                # Le logo en haut à gauche
                image_pil = Image.open("images/logo.jpg")
                self.bg_image = ctk.CTkImage(light_image=image_pil, dark_image=image_pil, size=(84, 72))
                self.label_logo = ctk.CTkLabel(self.frame_page, text="", image=self.bg_image)
                self.label_logo.place(relx=0.05, rely=0.05)

                # Titre principal de la page
                self.label_titre_page = ctk.CTkLabel(self.frame_page, text="Créer une équipe - Choisir les joueurs", text_color="black", font=("Arial", 30, "bold"))
                self.label_titre_page.place(relx=0.53, rely=0.13, anchor="center")

                # Sous-titre affichant le nom de l'équipe en cours de création
                self.label_titre_page = ctk.CTkLabel(self.frame_page, text="Équipe " + self.nom, text_color="black", font=("Arial", 30, "bold"))
                self.label_titre_page.place(relx=0.55, rely=0.2, anchor="center")

                
                ######### CRÉER UN NOUVEAU JOUEUR ###############
                # Label "Nouveau Participant"
                self.label_ecrire_nom = ctk.CTkLabel(self.frame_page, text="Nouveau Participant:", text_color="black", font=("Arial", 17, "bold"), height=35, width=175)
                self.label_ecrire_nom.place(relx=0.19, rely=0.7, anchor="center")

                # Entrée pour que l'utilisateur écrive le nom des joueurs qu'il veut créer
                self.entry_nom = ctk.CTkEntry(self.frame_page, placeholder_text="écrire le nom", textvariable=self.nom_entree)
                self.entry_nom.place(relx=0.4, rely=0.71, anchor="center")
                
                # Bouton qui appelle la fonction pour créer le nouveau participant
                self.bouton_creer_nouveau_participant = ctk.CTkButton(self.frame_page, text="Créer", width=50, command=self.creer_participant)
                self.bouton_creer_nouveau_participant.place(relx=0.54, rely=0.7, anchor="center")


                                        ############## CHOISIR PARMI LES PARTICIPANTS DÉJÀ EXISTANTS ############
                # Label pour dire que ce sont les participants existants
                self.label_participant_existant = self.label_participant = ctk.CTkLabel(self.frame_page, text="Participants\n Existants", text_color="black", font=("Arial", 14, "bold"))
                self.label_participant_existant.place(relx=0.2, rely=0.4, anchor="center")
                
                # Bouton qui ajoute le participant à la liste interactive des participants et qui l'enlève de la combobox
                self.bouton_ajouter_participant = ctk.CTkButton(self.frame_page, text="Ajouter", command=self.ajouter_participant)
                self.bouton_ajouter_participant.place(relx=0.6, rely=0.4, anchor="center")
                
                # Combobox des participants existants qui ne sont pas dans la liste interactive de participants
                self.combobox_particpants_existants = ctk.CTkComboBox(self.frame_page)
                self.actualiser_combobox_participants()
                self.combobox_particpants_existants.place(relx=0.4, rely=0.4, anchor="center")


                                        ############# LISTE INTERACTIVE DES PARTICIPANTS CHOISIS ###############
                # Label pour dire que c'est la liste des participants
                self.label_participant = ctk.CTkLabel(self.frame_page, text="Participants\nde l'équipe", text_color="black", font=("Arial", 14, "bold"))
                self.label_participant.place(relx=0.85, rely=0.25, anchor="center")
                
                # Label pour dire le nombre de participants de l'équipe
                self.nb_participants = ctk.CTkLabel(self.frame_page, text="(" + str(len(self.selection)) + ")", text_color="black", font=("Arial", 14, "bold"))
                self.nb_participants.place(relx=0.92, rely=0.25, anchor="center")
                
                # Le frame défilable où les participants choisis seront affichés
                self.frame_interactif = ctk.CTkScrollableFrame(self.frame_page, width=170, height=190)
                self.frame_interactif.place(relx=0.85, rely=0.55, anchor="center")


                ############# BOUTONS DE NAVIGATION ET VALIDATION ###############
                # Bouton pour retourner à l'accueil sans sauvegarder
                from accueil import Accueil
                self.button_accueil = ctk.CTkButton(self.frame_page, text="Aller à l'ACCUEIL", command=lambda: self.controlleur.changer_page(Accueil), fg_color="blue", width=140, height=28)
                self.button_accueil.place(relx=0.15, rely=0.85, anchor="center")

                # Bouton pour valider et créer l'équipe avec les joueurs sélectionnés
                button_aller_page_participant = ctk.CTkButton(self.frame_page, text="Mettre à jour l'équipe", command=self.actualiser_equipe, fg_color="blue", width=140, height=28)
                button_aller_page_participant.place(relx=0.8, rely=0.85, anchor="center")


        # Fonction qui valide le nom entré, crée un nouveau joueur et l'ajoute directement à l'équipe
        def creer_participant(self):
                nom = self.nom_entree.get()
                banqueNoms = [participant.nom for participant in self.controlleur.mes_participants.banqueParticipant]

                # On s'assure que le nom du participant ne fasse pas plus de 20 caractères
                if len(nom) > 20:
                        messagebox.showerror("erreur", "Votre nom doit faire moins de 20 caractères")
                        return 0
                
                # On s'assure que le nom du participant n'existe pas déjà
                if nom in banqueNoms:
                        messagebox.showerror("erreur", "Ce nom existe déjà")
                        return 0

                # On s'assure que l'utilisateur a rentré un nom de participant
                if nom == "":
                        messagebox.showerror("erreur", "Tu dois entrer un nom !")
                        return 0

                # On s'assure que l'utilisateur n'a pas rentré le caractère | dans son nom de participant, car c'est comme cela que
                # j'affiche les équipes dans Page_Gerer_Participants
                for caractere in nom:
                        if caractere == "|": 
                                messagebox.showerror("erreur", "Nom du participant invalide, le caractère ' | ' interdits")
                                return 

                # On vérifie si l'utilisateur a mis au moins une lettre ou un symbole, pour ne pas qu'il y ait d'erreurs plus tard       
                if nom.isdigit():
                        messagebox.showerror("ERREUR", "Ton nom doit contenir au moins une lettre ou un symbole")
                        return

                # On va chercher l'id du joueur selon si la liste est plus grande que 0 ou pas
                if len(self.controlleur.mes_participants.banqueParticipant) > 0:
                        id = self.controlleur.mes_participants.banqueParticipant[-1].id + 1
                # Si la liste est vide, on donne 1 comme id
                else: 
                        id = 1

                # On crée le participant dans la banque globale
                self.controlleur.mes_participants.creerParticipant(id, nom, self.categorie, self.controlleur.mes_participants.banqueParticipant)
                # On va le chercher avec son nom
                nouveau_participant = self.controlleur.mes_participants.rechercherParticipantNom(nom)
                # On l'ajoute à la liste des participants que l'utilisateur peut choisir, si jamais
                # il décide de l'enlever de l'équipe il peut quand même le rechoisir par après
                self.participants.append(nouveau_participant)
                # On l'ajoute à la liste à droite des participants choisis
                self.selection.append(nouveau_participant)
                # On vide l'entrée de nom
                self.nom_entree.set("")
                # On actualise toute l'interface
                self.actualiser_scrollable_frame()
                self.actualiser_combobox_participants()
                self.label_nb_participant()


        ###### Fonction qui met à jour le frame interactif, c'est le même code que celui que Damien
        ###### avait utilisé, mais expliqué et avec mes variables
        def actualiser_scrollable_frame(self):
                # On détruit tous les anciens widgets
                for widget in self.frame_interactif.winfo_children():
                        widget.destroy()

                # Pour tous les participants dans la sélection, on crée un frame composé 
                # d'un label et d'un bouton pour supprimer le joueur de la sélection.
                # Ici il n'y a pas de self avant le nom des variables pour ne pas écraser
                # celles d'avant à chaque itération
                for participant in self.selection:
                        nouveau_participant = next((participant1 for participant1 in self.selection), None)
                        
                        if nouveau_participant is None:
                                continue

                        # On crée le frame pour chacun des participants
                        frame_particpant = ctk.CTkFrame(self.frame_interactif)
                        frame_particpant.pack(fill="x", pady=2)

                        # Le label pour chaque nom de participant
                        label_par_participant = ctk.CTkLabel(frame_particpant, text=participant.nom, width=105).pack(side="left")
                        # Le bouton pour retirer chaque participant
                        bouton_retirer_particpant = ctk.CTkButton(frame_particpant, text="X", width=24, command=lambda p=participant: self.retirer_participant(p)).pack(side="right")


        # Fonction pour retirer les participants de la sélection
        def retirer_participant(self, participant):
                # On l'enlève de la sélection à droite
                self.selection.remove(participant)
                # On met à jour le frame à droite, la combobox et le label qui montre le nombre de participants
                self.actualiser_scrollable_frame()
                self.actualiser_combobox_participants()
                self.label_nb_participant()
                

        # Fonction qui met à jour la liste déroulante des participants disponibles
        def actualiser_combobox_participants(self):
                # On garde uniquement les participants disponibles qui ne sont pas déjà dans la sélection
                nouvelle_liste = [participant.nom for participant in self.participants if participant not in self.selection]
                # On met à jour les choix de la combobox (ou "Aucun joueur" si la liste est vide)
                self.combobox_particpants_existants.configure(values=nouvelle_liste or ["Aucun joueur"])

                # On affiche par défaut le premier joueur disponible dans la boîte
                if nouvelle_liste:
                        self.combobox_particpants_existants.set(nouvelle_liste[0])
                else:
                        self.combobox_particpants_existants.set("Aucun joueur")


        # Fonction qui ajoute le joueur choisi dans la combobox vers la liste de l'équipe
        def ajouter_participant(self):
                # On récupère l'objet participant à partir du nom sélectionné dans la combobox
                participant = self.controlleur.mes_participants.rechercherParticipantNom(self.combobox_particpants_existants.get())

                # Si un participant valide a été trouvé (et pas "Aucun joueur")
                if participant is not None:
                        # On l'ajoute à la sélection de l'équipe
                        self.selection.append(participant)
                        # On rafraîchit tous les affichages de la page
                        self.actualiser_combobox_participants()
                        self.actualiser_scrollable_frame()
                        self.label_nb_participant()


        # Fonction qui valide la composition de l'équipe et l'enregistre dans le contrôleur
        def actualiser_equipe(self):
                # On vérifie que l'équipe contient au moins 2 joueurs
                if len(self.selection) < 2:
                        messagebox.showerror("erreur", "Votre équipe doit être composé d'au moins 2 participants")
                        return 0
                
                # On vérifie que l'équipe ne dépasse pas la limite maximale de joueurs
                if len(self.selection) > 16:
                        messagebox.showerror("erreur", "Votre équipe doit être composé d'au plus 15 participants")
                        return 0
                
                # Sécurité supplémentaire pour s'assurer que le nom d'équipe n'est pas uniquement composé de chiffres
                if self.nom.isdigit():
                        messagebox.showerror("ERREUR", "Ton nom doit contenir au moins une lettre ou un symbole")
                        return

                # Pour chaque joueur sélectionné, on met à jour son attribut "equipe" dans la banque de participants
                for participantchoisi in self.selection:
                        participant_a_modifier = self.controlleur.mes_participants.rechercherParticipantNom(participantchoisi.nom)
                        participant_a_modifier.equipe = self.nom
                        print(participant_a_modifier.nom)
                        print(self.nom)

                # On extrait uniquement les noms des joueurs pour créer l'objet équipe
                liste_noms = [participant.nom for participant in self.selection]
                # On génère un nouvel identifiant pour l'équipe
                id = len(self.controlleur.mes_equipes.banqueEquipe) + 1
                # On crée la nouvelle équipe et on l'ajoute à la banque d'équipes du contrôleur
                nouvelle_equipe = self.controlleur.mes_equipes.creerEquipe(id, self.nom, self.categorie, liste_noms)
                self.controlleur.mes_equipes.banqueEquipe.append(nouvelle_equipe)
                
                # On retourne à la page d'accueil une fois l'équipe créée
                from accueil import Accueil
                self.controlleur.changer_page(Accueil)


        # Fonction qui met à jour le compteur de joueurs affiché au-dessus de la liste de droite
        def label_nb_participant(self):
                self.nb_participants.configure(text="(" + str(len(self.selection)) + ")")