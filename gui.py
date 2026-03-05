import tkinter as tk
from shunting_yard import tokenize, infix_to_postfix, evaluate_postfix

def calculer(expression: str):
    try:
        tokens = tokenize(expression)
        postfix = infix_to_postfix(tokens)
        reponse = evaluate_postfix(postfix)
        champ_postfix.config(text=f"Notation postfixée: {postfix}")
        champ_resultat.config(text=f"Résultat: {reponse}")
        champ_erreur.config(text="")
    except Exception as e:
        champ_erreur.config(text=f"Erreur: {str(e)}")
        champ_postfix.config(text="")
        champ_resultat.config(text="")

fenetre = tk.Tk()
fenetre.title("Calculatrice Shunting Yard")
equation = tk.StringVar()
    
champ_saisie = tk.Entry(fenetre, textvariable=equation)
#lambda: calculer(equation.get()) est une fonction anonyme qui appelle la fonction calculer avec
# l'argument equation.get() lorsque le bouton est cliqué. Cela permet de récupérer la valeur saisie
# dans le champ de saisie et de l'utiliser pour effectuer le calcul.
bouton_calculer = tk.Button(fenetre, text="calculer", command=lambda: calculer(equation.get()))
champ_postfix = tk.Label(fenetre, text="")
champ_resultat = tk.Label(fenetre, text="")
champ_erreur = tk.Label(text="", fg="red")

champ_saisie.pack()
bouton_calculer.pack()
champ_postfix.pack()
champ_resultat.pack()
champ_erreur.pack()


fenetre.mainloop()