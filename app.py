# -*- coding: utf-8 -*-
# =====================================================================
# TP 6 : Python / Flask  -  Programmation Avancée (PRAVAN)
# Application principale : gestion d'une liste de personnes (côté serveur)
# Chaque concept est commenté avec le numéro du slide du cours (Chapitre 6)
# =====================================================================

# Ici on importe un module existant (le module "json" fait partie de Python),
# vu dans les slides 46 à 50 (Les modules).
import json

# Ici on importe le module Flask et ses fonctions : Flask (slide 98),
# render_template (slide 113), request (slides 125 et 132).
# redirect et url_for sont aussi des fonctions du module flask
# (utilisées pour revenir à la page d'accueil ; pas détaillées dans le cours).
from flask import Flask, render_template, request, redirect, url_for

# Ici on instancie une application Flask (slide 99).
app = Flask(__name__)

# Ici on déclare une liste de dictionnaires appelée "persons" (slides 26, 31 et 32).
# Chaque dictionnaire = paires clé:valeur (slide 31) avec les attributs nom, prenom, points.
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15},
]


# Ici on définit une fonction (slide 41) qui calcule le résumé du tableau :
# le nombre de lignes et le total de points. Elle retourne deux valeurs.
def calculer_resume():
    # len() donne le nombre d'éléments de la liste (slide 26).
    lignes = len(persons)
    total = 0  # Variable créée à l'affectation (slides 23 et 24).
    # Ici on utilise une Boucle for (slide 38) pour parcourir la liste.
    for p in persons:
        # Opérateur arithmétique += (slide 34).
        total += p["points"]
    return lignes, total


# ---------------------------------------------------------------------
# Route "/" : page d'accueil (index.html)
# @app.route est un décorateur qui mappe la route sur la fonction (slides 105 à 108).
# ---------------------------------------------------------------------
@app.route("/")
def index():
    lignes, total = calculer_resume()
    # render_template retourne un document HTML du dossier "templates" (slides 113 à 115).
    # On passe les valeurs en paramètres pour les afficher avec Jinja (slide 126).
    return render_template("index.html", persons=persons, lignes=lignes, points=total)


# ---------------------------------------------------------------------
# Route "/formAdd" : affiche le formulaire d'insertion (formAdd.html)
# (route -> fonction, slides 105 à 108)
# ---------------------------------------------------------------------
@app.route("/formAdd")
def formAdd():
    return render_template("formAdd.html")


# ---------------------------------------------------------------------
# Route "/addPerson" : récupère les données du formulaire envoyées avec POST
# La méthode POST envoie les données dans le corps de la requête (slides 131 et 132).
# ---------------------------------------------------------------------
@app.route("/addPerson", methods=["POST"])
def addPerson():
    # On consulte l'objet form de request pour accéder aux champs (slide 132).
    nom = request.form.get("nom", "").strip()
    prenom = request.form.get("prenom", "").strip()
    points = request.form.get("points", "").strip()

    # Condition if (slides 35 et 36) : on vérifie que les champs sont remplis
    # et que "points" est bien un nombre. Opérateurs logiques "and" (slide 34).
    if nom and prenom and points.isdigit():
        # Ajouter un item à la liste avec append (slide 27) ;
        # on crée un nouveau dictionnaire (slide 31).
        persons.append({"nom": nom, "prenom": prenom, "points": int(points)})

    # On revient à la page d'accueil ("/") après l'ajout.
    return redirect(url_for("index"))


# ---------------------------------------------------------------------
# Route "/formDelete" : affiche le formulaire de suppression (formDelete.html)
# (slides 105 à 108)
# ---------------------------------------------------------------------
@app.route("/formDelete")
def formDelete():
    return render_template("formDelete.html")


# ---------------------------------------------------------------------
# Route "/deletePerson" : supprime la ligne dont le numéro (id) est envoyé avec POST
# (slides 131 et 132)
# ---------------------------------------------------------------------
@app.route("/deletePerson", methods=["POST"])
def deletePerson():
    # Récupération du champ "id" du formulaire (slide 132).
    id_ligne = request.form.get("id", "").strip()

    # Condition (slides 35 et 36) avec opérateurs de comparaison et logiques (slide 34).
    # Le numéro affiché commence à 1, alors que l'index d'une liste commence à 0 (slide 26).
    if id_ligne.isdigit() and 1 <= int(id_ligne) <= len(persons):
        # pop supprime l'item à l'index donné (slide 27 : Ajouter/Supprimer/Modifier).
        persons.pop(int(id_ligne) - 1)

    return redirect(url_for("index"))


# ---------------------------------------------------------------------
# Route "/dataJson" : affiche le JSON qui encode persons, lignes et points
# ---------------------------------------------------------------------
@app.route("/dataJson")
def dataJson():
    lignes, total = calculer_resume()
    # Un dictionnaire contenant une liste de dictionnaires (slides 31 et 32)
    # peut être transformé en JSON (slide 33).
    donnees = {"data": persons, "lignes": lignes, "points": total}
    # json.dumps transforme le dictionnaire en texte JSON (slide 33).
    texte_json = json.dumps(donnees, ensure_ascii=False)
    # On passe le JSON au template en paramètre (slide 126).
    return render_template("dataJson.html", texte_json=texte_json)


# ---------------------------------------------------------------------
# Lancement du serveur Flask (slides 89 à 91) :
# le serveur écoute sur le port 5000 de la machine locale, 127.0.0.1 (slides 92 et 96).
# Cette condition est la structure d'un programme Python (slide 56).
# ---------------------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
