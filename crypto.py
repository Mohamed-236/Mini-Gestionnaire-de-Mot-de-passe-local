# =========================================================================
# crypto.py
# Rôle :
# - Chiffrer les mots de passe avant de les stocker
# - Déchiffrer les mots de passe lors de la lecture
# Le fichier JSON devient totalement illisible sans le mot de passe maître
# =========================================================================


# -------------------------------
# IMPORTATIONS
# -------------------------------

import json
# json : permet de convertir les structures Python (list, dict)
#        en texte JSON et inversement

import base64
# base64 : permet d'encoder la clé sous une forme acceptée par Fernet

from cryptography.fernet import Fernet
# Fernet : implémente un chiffrement symétrique sécurisé (AES + HMAC)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
# PBKDF2HMAC : algorithme qui transforme un mot de passe
# en clé cryptographique forte

from cryptography.hazmat.primitives import hashes
# hashes : fournit des algorithmes de hash (ici SHA-256)

import os
# os : utilisé pour générer des données aléatoires (salt)
#      et vérifier l'existence des fichiers


# -------------------------------
# CONSTANTE
# -------------------------------

DATA_FILE = "motdepasse.json"
# Nom du fichier qui contiendra les données chiffrées
# Même s'il s'appelle .json, son contenu sera illisible


# =============================
# FONCTION : derive_key
# =============================
def derive_key(master_password: str, salt: bytes) -> bytes:
    """
    Transforme le mot de passe maître en une clé de chiffrement AES

    master_password : mot de passe maître saisi par l'utilisateur
    salt            : valeur aléatoire qui renforce la sécurité

    Retour :
    - clé cryptographique utilisable par Fernet
    """

    # Création de l'objet PBKDF2
    # Il va "étirer" le mot de passe pour le rendre résistant au brute-force
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),  # algorithme de hash utilisé
        length=32,                  # longueur de la clé finale (32 octets = 256 bits)
        salt=salt,                  # sel aléatoire
        iterations=100_000          # nombre d'itérations (plus c'est grand, plus c'est sûr)
    )

    # Le mot de passe est converti en bytes,
    # puis transformé en clé,
    # puis encodé en base64 (format exigé par Fernet)
    return base64.urlsafe_b64encode(
        kdf.derive(master_password.encode())
    )


# =============================
# FONCTION : sauvegarder_donnees
# =============================
def sauvegarder_donnees(data: list, master_password: str):
    """
    Chiffre et sauvegarde les mots de passe dans le fichier

    data            : liste de dictionnaires (service, username, password)
    master_password : mot de passe maître
    """

    # Génération d'un sel aléatoire de 16 octets
    # Le sel empêche les attaques par tables arc-en-ciel
    salt = os.urandom(16)

    # Génération de la clé à partir du mot de passe maître et du sel
    key = derive_key(master_password, salt)

    # Création de l'objet Fernet avec la clé générée
    fernet = Fernet(key)

    # Conversion des données Python → JSON → bytes
    json_bytes = json.dumps(
        data,
        ensure_ascii=False,  # autorise les caractères accentués
        indent=4             # uniquement pour la structure AVANT chiffrement
    ).encode()

    # Chiffrement réel des données
    encrypted = fernet.encrypt(json_bytes)

    # Écriture dans le fichier :
    # - les 16 premiers octets = le sel
    # - le reste = données chiffrées
    with open(DATA_FILE, "wb") as f:
        f.write(salt + encrypted)


# =============================
# FONCTION : charger_donnees
# =============================
def charger_donnees(master_password: str) -> list:
    """
    Déchiffre le fichier et retourne les mots de passe sous forme Python

    master_password : mot de passe maître saisi par l'utilisateur
    """

    # Si le fichier n'existe pas encore,
    # cela signifie qu'aucun mot de passe n'a été enregistré
    if not os.path.exists(DATA_FILE):
        return []

    # Lecture complète du fichier en mode binaire
    with open(DATA_FILE, "rb") as f:
        content = f.read()

    # Extraction du sel (16 premiers octets)
    salt = content[:16]

    # Extraction des données chiffrées (le reste du fichier)
    encrypted = content[16:]

    # Régénération de la clé à partir du mot de passe maître et du sel
    key = derive_key(master_password, salt)

    # Création de l'objet Fernet avec la clé
    fernet = Fernet(key)

    try:
        # Déchiffrement des données
        decrypted = fernet.decrypt(encrypted)

        # Conversion :
        # bytes → texte JSON → objets Python
        return json.loads(decrypted.decode())

    except Exception:
        # Cette erreur apparaît si :
        # - le mot de passe maître est incorrect
        # - le fichier a été modifié ou corrompu
        raise ValueError(
            "Impossible de déchiffrer le fichier. Mot de passe maître incorrect ?"
        )
