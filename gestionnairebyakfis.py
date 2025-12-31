# =========================================================================
# MINI GESTIONNAIRE DE MOT DE PASSE - Sécurisé
# =========================================================================

import getpass
from security import securiser_acces
from crypto import charger_donnees, sauvegarder_donnees

# =============================
# Vérification accès
# =============================
if not securiser_acces():
    exit()

print("\n✅ Bienvenue dans le gestionnaire sécurisé !")

master_password = getpass.getpass("Entrez votre mot de passe maître pour accéder aux données : ")

# =============================
# Fonctions de gestion
# =============================

def enregistrer_mdp(data):
    print("\n---  Enregistrement d'un mot de passe ---")
    service = input("Nom du service : ").strip()
    username = input("Nom d'utilisateur (optionnel) : ").strip()
    password = getpass.getpass("Mot de passe : ")

    if not service or not password:
        print("❌ Service et mot de passe obligatoires.")
        return

    data.append({
        "service": service,
        "username": username,
        "password": password
    })
    sauvegarder_donnees(data, master_password)
    print("✅ Mot de passe enregistré.")

def rechercher_par_service(data):
    service = input("\nNom du service à rechercher :").strip().lower()
    trouve = False
    for item in data:
        if item["service"].lower() == service:
            print("\n🔐 Mot de passe trouvé")
            print(f"Service     : {item['service']}")
            print(f"Utilisateur : {item['username']}")
            print(f"Mot de passe: {item['password']}")
            trouve = True
    if not trouve:
        print("❌ Aucun mot de passe trouvé pour ce service.")

def rechercher_par_utilisateur(data):
    username = input("\nNom d'utilisateur à rechercher :").strip().lower()
    trouve = False
    for item in data:
        if item["username"].lower() == username:
            print("\n🔐 Mot de passe trouvé")
            print(f"Service     : {item['service']}")
            print(f"Utilisateur : {item['username']}")
            print(f"Mot de passe: {item['password']}")
            trouve = True
    if not trouve:
        print("❌ Aucun mot de passe trouvé pour cet utilisateur.")

def afficher_tout(data):
    if not data:
        print("\nAucun mot de passe enregistré.")
        return
    print("\n--- Liste complète des mots de passe ---")
    for i, item in enumerate(data, 1):
        print(f"\n{i}: ====================================")
        print(f"   Service     : {item['service']}")
        print(f"   Utilisateur : {item['username']}")
        print(f"   Mot de passe: {item['password']}")

# =============================
# Programme principal
# =============================
nom = input("Veuillez saisir votre nom :").upper()
print(f"\nBienvenue {nom} !")

# Chargement des données chiffrées
try:
    data = charger_donnees(master_password)
except ValueError as e:
    print(f"❌ {e}")
    exit()

# Boucle principale
while True:
    print("\n================ MENU ================")
    print("1. Enregistrer un mot de passe")
    print("2. Rechercher par service")
    print("3. Rechercher par utilisateur")
    print("4. Afficher tous les mots de passe")
    print("5. Quitter")
    print("=====================================")

    try:
        choix = int(input("Entrez le numéro de votre choix : "))
    except ValueError:
        print("❌ Veuillez entrer un chiffre valide.")
        continue

    if choix == 1:
        enregistrer_mdp(data)
    elif choix == 2:
        rechercher_par_service(data)
    elif choix == 3:
        rechercher_par_utilisateur(data)
    elif choix == 4:
        afficher_tout(data)
    elif choix == 5:
        print("🔒 Merci d'avoir utilisé le gestionnaire ! À bientôt.")
        break
    else:

        print("❌ Choix invalide.")
