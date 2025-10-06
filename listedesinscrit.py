#fenetre d'affichage de la liste des inscrits
from tkinter import *
from PIL import Image, ImageTk
from inscrits import lire_personnes

def listeInscrit(fenetre, liste):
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
    Label(main_frame, text="photo", width=12, font=fontLabel, fg='white', bg="#FF7800").grid(row=0, column=0, padx=5, pady=5)
    Label(main_frame, text="prenom", width=15, font=fontLabel, fg='white', bg="#FF7800").grid(row=0, column=1, padx=5, pady=5)
    Label(main_frame, text="nom", width=10, font=fontLabel, fg='white', bg="#FF7800").grid(row=0, column=2, padx=5, pady=5)

    # Ligne blanche
    Frame(main_frame, height=2, bg='white').grid(row=1, column=0, columnspan=3, sticky='we', padx=5)

    # Contenu
    if liste:
        for i, p in enumerate(liste, start=2):
            try:
                img = Image.open(p.photo)
                img = img.resize((60, 60), Image.Resampling.LANCZOS)
                photo_img = ImageTk.PhotoImage(img)
                photo_label = Label(main_frame, image=photo_img, bg="#FF7800")
                photo_label.image = photo_img  # éviter le garbage collector
            except:
                photo_label = Label(main_frame, text="Erreur", fg='white', bg="#FF7800")

            photo_label.grid(row=i, column=0, padx=5, pady=5)
            Label(main_frame, text=p.prenom, font=fontLabel, fg='white', bg="#FF7800").grid(row=i, column=1, sticky='w')
            Label(main_frame, text=p.nom, font=fontLabel, fg='white', bg="#FF7800").grid(row=i, column=2, sticky='w')

        # Ligne de statut
        Label(newFen, text=f"{len(liste)} inscrits pour le moment", font="arial 10 bold", fg='white', bg="#FF7800").pack(fill=X, pady=10)

    else:
        Label(main_frame, text="Aucun inscrit pour le moment", font='arial 10 bold', fg='white', bg="#FF7800").grid(row=2, column=0, columnspan=3, pady=10)

    newFen.mainloop()
