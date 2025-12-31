# =========================================================================
# security.py
# Gestion du mot de passe maître
# Rôle :
# - Créer un mot de passe maître la première fois
# - Vérifier le mot de passe maître à chaque lancement
# =========================================================================

# -------------------------------
# IMPORTATIONS
# -------------------------------

import os          # pour vérifier si le fichier de mot de passe existe
import hashlib     # pour hasher le mot de passe (SHA-256)
import getpass     # pour masquer la saisie du mot de passe à l'écran


# -------------------------------
# CONSTANTES
# -------------------------------

MASTER_FILE = "master.hash"  
# Fichier qui stocke le hash du mot de passe maître
# Le mot de passe réel n'est jamais stocké, uniquement son hash


# =============================
# FONCTION : hash_password
# =============================
def hash_password(password: str) -> str:
    """
    Transforme un mot de passe en hash SHA-256
    Le hash est irréversible (on ne peut pas retrouver le mot de passe d'origine)
    """
    return hashlib.sha256(password.encode()).hexdigest()


# =============================
# FONCTION : creer_mot_de_passe_maitre
# =============================
def creer_mot_de_passe_maitre():
    """
    Crée le mot de passe maître la première fois que le programme est utilisé
    """

    print("\n🔐 Première utilisation détectée")

    while True:
        # getpass : la saisie est masquée pour la sécurité
        mdp1 = getpass.getpass("Créer un mot de passe maître : ")
        mdp2 = getpass.getpass("Confirmer le mot de passe : ")

        # Vérifie que le mot de passe n'est pas vide
        if not mdp1:
            print("❌ Mot de passe vide interdit")
            continue

        # Vérifie que la confirmation correspond
        if mdp1 != mdp2:
            print("❌ Les mots de passe ne correspondent pas")
            continue

        # Écriture du hash dans le fichier MASTER_FILE
        with open(MASTER_FILE, "w") as f:
            f.write(hash_password(mdp1))

        print("✅ Mot de passe maître créé avec succès")
        break


# =============================
# FONCTION : verifier_mot_de_passe_maitre
# =============================
def verifier_mot_de_passe_maitre() -> bool:
    """
    Demande à l'utilisateur de saisir le mot de passe maître
    et compare le hash avec celui stocké dans le fichier
    Retourne True si correct, False sinon
    """

    # Lecture du hash existant dans le fichier
    with open(MASTER_FILE, "r") as f:
        hash_enregistre = f.read().strip()

    # Saisie masquée du mot de passe
    mdp = getpass.getpass("Mot de passe maître : ")

    # Comparaison du hash saisi avec le hash enregistré
    if hash_password(mdp) == hash_enregistre:
        print("✅ Accès autorisé")
        return True
    else:
        print("❌ Mot de passe incorrect")
        return False


# =============================
# FONCTION : securiser_acces
# =============================
def securiser_acces() -> bool:
    """
    Fonction principale à appeler dans le programme principal
    - Si le mot de passe maître n'existe pas → le créer
    - Sinon → vérifier le mot de passe saisi
    Retourne True si accès autorisé, False sinon
    """

    # Vérifie si le fichier MASTER_FILE existe
    if not os.path.exists(MASTER_FILE):
        creer_mot_de_passe_maitre()

    # Vérifie le mot de passe maître
    return verifier_mot_de_passe_maitre()
