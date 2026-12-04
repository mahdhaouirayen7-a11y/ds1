import json, os

FICHIER = "taches.json"
taches = []  # chaque tâche : {"titre": str, "terminee": bool}

def charger():
    global taches
    if os.path.exists(FICHIER):
        with open(FICHIER, encoding="utf-8") as f:
            taches = json.load(f)

def sauvegarder():
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(taches, f, ensure_ascii=False, indent=2)

def afficher():
    if not taches:
        print("Aucune tâche.")
    for i, t in enumerate(taches, 1):
        etat = "Terminée" if t["terminee"] else "À faire"
        print(f"{i}. {t['titre']} [{etat}]")

def choisir_numero():
    try:
        n = int(input("Numéro de la tâche : "))
    except ValueError:
        print("Veuillez saisir un nombre.")
        return None
    if 1 <= n <= len(taches):
        return n - 1
    print("Ce numéro n'existe pas.")
    return None
def ajouter():
    titre = input("Titre : ").strip()
    if titre:
        taches.append({"titre": titre, "terminee": False})
def rechercher():
    mot = input("Mot à chercher : ").lower()
    trouve = False
    for i, t in enumerate(taches, 1):
        if mot in t["titre"].lower():
            print(f"{i}. {t['titre']}")
            trouve = True
    if not trouve:
        print("Aucun résultat.")
# --- Fonctionnalités V2 ---
def modifier():
    i = choisir_numero()
    if i is not None:
        taches[i]["titre"] = input("Nouveau titre : ").strip()

def supprimer():
    i = choisir_numero()
    if i is not None:
        if input(f"Supprimer '{taches[i]['titre']}' ? (o/n) : ").lower() == "o":
            taches.pop(i)

def terminer():
    i = choisir_numero()
    if i is not None:
        taches[i]["terminee"] = True

def menu():
    charger()
    actions = {"1": ajouter, "2": afficher, "3": rechercher,
               "4": modifier, "5": supprimer, "6": terminer}
    while True:
        print("\n1.Ajouter 2.Afficher 3.Rechercher 4.Modifier "
              "5.Supprimer 6.Terminer 7.Quitter")
        choix = input("Choix : ")
        if choix == "7":
            sauvegarder()
            break
        actions.get(choix, lambda: print("Choix invalide."))()

menu()