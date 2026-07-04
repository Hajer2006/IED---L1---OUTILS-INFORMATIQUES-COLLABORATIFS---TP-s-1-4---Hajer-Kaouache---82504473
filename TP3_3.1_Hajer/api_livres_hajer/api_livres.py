# *******************************************************
# Nom ......... : api_livres.py
# Rôle ........ : Création d’une API REST avec FastAPI pour gérer une collection de livre
# Auteur ...... : Hajer Kaouache 
# Version ..... : V0.1 du 10/05/2026
# Licence ..... : Réalisé dans le cadre du cours UE Outils informatiques collaboratifs (Exercice 3.1)
# Usage ....... : Consulter, ajouter, modifier et supprimer des livres via une API FastAPI
# ******************************************************* 

# Import des bibliothèques
# FastAPI permet de créer l'API REST
# HTTPException permet de gérer les erreurs 
from fastapi import FastAPI, HTTPException

# Mongita est une base de données locale
from mongita import MongitaClientDisk

# BaseModel sert à définir la structure des données
from pydantic import BaseModel

# On crée un modèle qui décrit un livre
# C’est la structure que chaque livre devra respecter dans l’API
class Livre(BaseModel):
    
    # le titre du livre
    titre: str

    # le nom de l’auteur
    auteur: str

    # le type de livre (ex : thriller, romance…)
    genre: str

    # l’année de publication
    annee: int

    # la note du livre (sur 5)
    note: int

    # l’identifiant unique du livre
    id: int

# Création de l’application FastAPI
# C’est l’objet principal qui va gérer toutes les routes de l’API
app = FastAPI()

# Connexion à la base de données locale Mongita
# (base de données stockée directement sur l’ordinateur)
client = MongitaClientDisk()

# Création de la base de données
db = client.db

# Création / accès à la collection "Livres"
# C’est ici que seront stockés tous les livres
Livres = db.Livres

# Route principale de l’API
# Quand on ouvre http://localhost:8000/, cette fonction s’exécute
@app.get("/")
async def root():

    # Message affiché pour vérifier que l’API fonctionne
    return {"message": "Bienvenue sur mon API de livres"}

# Vérifie si la collection "Livres" est vide
# count_documents({}) compte le nombre de livres dans la base
if Livres.count_documents({}) == 0:

    # Si la base est vide, on ajoute plusieurs livres automatiquement
    # insert_many() permet d’insérer plusieurs enregistrements en une seule fois
    Livres.insert_many([

        # Chaque ligne correspond à un livre avec :
        # son titre, son auteur, son genre, son année, sa note et son identifiant 
        {"titre":"Toutes ses fautes","auteur":"Andrea Mara","genre":"Thriller psychologique","annee":2024,"note":4,"id":1},
        {"titre":"La Librairie de Téhéran","auteur":"Marjan Kamali","genre":"Romance historique","annee":2019,"note":5,"id":2},
        {"titre":"Tant que fleuriront les citronniers","auteur":"Zoulfa Katouh","genre":"Romance contemporaine","annee":2022,"note":5,"id":3},
        {"titre":"Là où brillent les étoiles","auteur":"Nadia Hashimi","genre":"Roman historique","annee":2022,"note":5,"id":4},
        {"titre":"Pourvu que la nuit s’achève","auteur":"Nadia Hashimi","genre":"Roman historique","annee":2017,"note":4,"id":5},
        {"titre":"La Perle et la Coquille","auteur":"Nadia Hashimi","genre":"Roman historique","annee":2014,"note":5,"id":6},
        {"titre":"La Vérité sur l’affaire Harry Quebert","auteur":"Joël Dicker","genre":"Thriller","annee":2012,"note":5,"id":7},
        {"titre":"Mille soleils splendides","auteur":"Khaled Hosseini","genre":"Roman historique","annee":2007,"note":4,"id":8},
        {"titre":"Je vais mieux","auteur":"David Foenkinos","genre":"Roman contemporain","annee":2013,"note":4,"id":9},
        {"titre":"Deux sœurs","auteur":"David Foenkinos","genre":"Roman contemporain","annee":2019,"note":4,"id":10},
        {"titre":"La Psy","auteur":"Freida McFadden","genre":"Thriller psychologique","annee":2021,"note":5,"id":11},
        {"titre":"La Chirurgienne","auteur":"Leslie Wolfe","genre":"Thriller médical","annee":2025,"note":4,"id":12},
        {"titre":"Les Nuits blanches","auteur":"Dostoïevski","genre":"Classique","annee":1848,"note":4,"id":13},
        {"titre":"Tant que le café est encore chaud","auteur":"Kawaguchi","genre":"Contemporain","annee":2015,"note":5,"id":14},
        {"titre":"La Fille du train","auteur":"Paula Hawkins","genre":"Thriller","annee":2015,"note":5,"id":15},
        {"titre":"La fille qui venait la nuit","auteur":"Nelle Lamarr","genre":"Thriller","annee":2021,"note":5,"id":16},
        {"titre":"Quelqu'un ment","auteur":"Sandra J. Paul","genre":"Thriller","annee":2023,"note":5,"id":17},
        {"titre":"La femme de ménage","auteur":"Freida McFadden","genre":"Thriller","annee":2022,"note":3,"id":18},
        {"titre":"Telle mère, telle fille","auteur":"Kimberly McCreight","genre":"Thriller","annee":2024,"note":5,"id":19},
        {"titre":"La Tresse","auteur":"Laetitia Colombani","genre":"Drame social","annee":2017,"note":4,"id":20},
        {"titre":"Au prochain arrêt","auteur":"Hiro Arikawa","genre":"Roman contemporain","annee":2011,"note":5,"id":21},
        {"titre":"Un lundi parfum matcha","auteur":"Michiko Aoyama","genre":"Roman japonais","annee":2023,"note":5,"id":22},
        {"titre":"Nous, malgré tout","auteur":"L.K. Imany","genre":"Romance","annee":2026,"note":4,"id":23},
        {"titre":"Jamais plus","auteur":"Colleen Hoover","genre":"Romance","annee":2016,"note":4,"id":24},
        {"titre":"Et ils meurent tous les deux à la fin","auteur":"Adam Silvera","genre":"Drame","annee":2017,"note":5,"id":25}
    ])

# Route GET permettant d’afficher tous les livres de la base
@app.get("/livres")
async def get_livres():
    existing_livres = Livres.find({})
    return [
        {key: livre[key] for key in livre if key != "_id"}
        for livre in existing_livres
    ]

# Route GET qui permet de récupérer un livre grâce à son identifiant
@app.get("/livres/{livre_id}")
async def get_livre_by_id(livre_id: int):
    if Livres.count_documents({"id": livre_id}) > 0:
        livre = Livres.find_one({"id": livre_id})
        return {key: livre[key] for key in livre if key != "_id"}
    raise HTTPException(status_code=404, detail=f"Aucun livre avec l'identifiant {livre_id} trouvé")


# Route POST qui permet d’ajouter un nouveau livre dans la base
@app.post("/livres")

# Fonction asynchrone qui reçoit les informations du livre
async def add_livre(livre: Livre):

    # Ajoute le livre dans la collection "Livres"
    # dict() transforme les données en dictionnaire Python
    Livres.insert_one(livre.dict())

    # Retourne le livre ajouté
    return livre

# Route PUT qui permet de modifier un livre existant
@app.put("/livres/{livre_id}")
async def update_livre(livre_id: int, livre: Livre):
    if Livres.count_documents({"id": livre_id}) > 0:
        Livres.replace_one({"id": livre_id}, livre.dict())
        return livre
    raise HTTPException(status_code=404, detail=f"Aucun livre avec cet identifiant {livre_id} trouvé")

# Route DELETE qui permet de supprimer un livre grâce à son identifiant
@app.delete("/livres/{livre_id}")
async def delete_livre(livre_id: int):
    delete_result = Livres.delete_one({"id": livre_id})
    if delete_result.deleted_count == 0:
        raise HTTPException(status_code=404, detail=f"Aucun livre avec cet identifiant {livre_id} n'existe")
    return {"OK": True}