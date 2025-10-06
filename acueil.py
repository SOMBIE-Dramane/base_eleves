
from tkinter import *
from tkinter.filedialog import askopenfilename
from tkinter.messagebox import showerror, showinfo
from PIL import Image, ImageTk

from inscrits import init_db, personne_existe, ajouter_personne, lire_personnes




# --- Interface graphique Tkinter ---
def parcourir():
    global imageName
    imn = askopenfilename(
        initialdir="/",
        title="Sélectionner une image",
        filetypes=(("Images", "*.png *.jpg *.jpeg *.JPG *.JPEG"),)
    )

    if imn:
        imageName = imn
        texte = imageName.split("/")
        photoEntre.configure(text=".../" + texte[-1])

def valider():
    global imageName
    prenom = prenomEntre.get().strip()
    nom = nomEntre.get().strip()
    photo = imageName

    if prenom and nom and photo:
        if personne_existe(prenom, nom):
            showerror(title="Formulaire invalide", message="Cet utilisateur existe déjà !")
        else:
            ajouter_personne(prenom, nom, photo)
            showinfo(title="Validation réussie", message=f"{prenom} a bien été ajouté.")
            reinitialiser()
    else:
        showerror(title="Formulaire invalide", message="Tous les champs doivent être renseignés.")

def reinitialiser():
    global imageName
    prenomEntre.delete(0, END)
    nomEntre.delete(0, END)
    imageName = ''
    photoEntre.configure(text="Aucune image sélectionnée")

# --- Fenêtre d'affichage stylée ---
def listeInscrit(fenetre):
    data = lire_personnes()

    newFen = Toplevel(fenetre)
    newFen.geometry("400x500+350+150")
    newFen.title("Liste des inscrits")
    fontLabel = 'arial 11 bold'

    # Titre
    titre = Label(newFen, text="Liste des gens inscrits", font="arial 14 bold", fg='white', bg="#FF7800")
    titre.pack(fill=X)

    # Conteneur principal
    main_frame = Frame(newFen, bg="#FF7800")
    main_frame.pack(fill=BOTH, expand=True, padx=5, pady=5)

    # En-têtes
    Label(main_frame, text="Photo", width=12, font=fontLabel, fg='white', bg="#FF7800").grid(row=0, column=0, padx=5, pady=5)
    Label(main_frame, text="Prénom", width=15, font=fontLabel, fg='white', bg="#FF7800").grid(row=0, column=1, padx=5, pady=5)
    Label(main_frame, text="Nom", width=10, font=fontLabel, fg='white', bg="#FF7800").grid(row=0, column=2, padx=5, pady=5)

    # Ligne blanche
    Frame(main_frame, height=2, bg='white').grid(row=1, column=0, columnspan=3, sticky='we', padx=5)

    # Contenu
    if data:
        for i, (prenom, nom, photo) in enumerate(data, start=2):
            try:
                img = Image.open(photo)
                img = img.resize((60, 60), Image.Resampling.LANCZOS)
                photo_img = ImageTk.PhotoImage(img)
                photo_label = Label(main_frame, image=photo_img, bg="#FF7800")
                photo_label.image = photo_img  # éviter le garbage collector
            except Exception as e:
                photo_label = Label(main_frame, text="Erreur", fg='white', bg="#FF7800")

            photo_label.grid(row=i, column=0, padx=5, pady=5)
            Label(main_frame, text=prenom, font=fontLabel, fg='white', bg="#FF7800").grid(row=i, column=1, sticky='w')
            Label(main_frame, text=nom, font=fontLabel, fg='white', bg="#FF7800").grid(row=i, column=2, sticky='w')

        # Ligne de statut
        Label(newFen, text=f"{len(data)} inscrits pour le moment", font="arial 10 bold", fg='white', bg="#FF7800").pack(fill=X, pady=10)

    else:
        Label(main_frame, text="Aucun inscrit pour le moment", font='arial 10 bold', fg='white', bg="#FF7800").grid(row=2, column=0, columnspan=3, pady=10)

# --- Initialisation ---
init_db()
imageName = ''

fen = Tk()
fen.geometry("320x360+300+150")
fen.title("Page d'inscription")

contenu = Canvas(fen, bg="#FF7800")
fontLabel = 'arial 13 bold'
fontEntre = 'arial 11 bold'

validation = Label(contenu, text="Entrez vos informations ici", font=fontLabel, fg='#FF7800', bg='white')
prenom = Label(contenu, text="Votre prénom :", font=fontLabel, fg='white', bg="#FF7800")
nom = Label(contenu, text="Votre nom :", font=fontLabel, fg='white', bg="#FF7800")
photo = Label(contenu, text="Votre photo :", font=fontLabel, fg='white', bg="#FF7800")

prenomEntre = Entry(contenu, font=fontEntre)
nomEntre = Entry(contenu, font=fontEntre)
photoEntre = Label(contenu, text="Aucune image sélectionnée", font='arial 8 bold', fg='white', bg='#FF7800')
buttonParcourir = Button(contenu, text="Pr", command=parcourir, fg='white', bg='#FF7800')

validation.grid(row=0, column=0, columnspan=2, pady=10)
prenom.grid(row=1, column=0, sticky=E, padx=5, pady=5)
nom.grid(row=2, column=0, sticky=E, padx=5, pady=5)
photo.grid(row=3, column=0, sticky=E, padx=5, pady=5)
prenomEntre.grid(row=1, column=1, padx=5, pady=5)
nomEntre.grid(row=2, column=1, padx=5, pady=5)
photoEntre.grid(row=3, column=1, padx=5, pady=5, sticky=W)
buttonParcourir.grid(row=3, column=1, padx=5, pady=5, sticky=E)

b1 = Button(fen, text="Valider", command=valider, width=10, fg='white', bg='#FF7800')
b2 = Button(fen, text="Réinitialiser", command=reinitialiser, width=10, fg='white', bg='#FF7800')
b3 = Button(fen, text="Voir la liste", command=lambda: listeInscrit(fen), width=10, fg='white', bg='#FF7800')

b1.grid(row=4, column=0, pady=5)
b2.grid(row=5, column=0, pady=5)
b3.grid(row=6, column=0, pady=5)
contenu.grid(row=0, column=0, padx=5, pady=5)

fen.mainloop()
