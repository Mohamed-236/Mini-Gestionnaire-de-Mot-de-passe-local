
#Ceci est un mini Gestionnaire de mot de passe pour me permettre de garder mes mots de passe 
#En securite afin de me permettre de les retrouver facilement et eviter le risque de compromission
# L'idee mes venu parceque javais besoin d'un gestionnaire securise a fin d'y garder mes multiple mot de passe
#Bien vrai qu'il exite de nombreux gestionnaire en ligne mais la securite m'inquiete trop en tant
#que hacker ethique





#Message d'acceuil
print("==========================================================")
print("Soyez le / la Bienvenu(e) dans Gestionnaire MDP by Yakfis")
print("===========================================================")

print("Gestionnaire by Yakfis vous permet d'enregistrer votre mot de passe en local\n afin d'en rassurer la securite lier au risque de compromission.")
print("Vous pouvez egalement consulter vos mot de passe sauvegarder en saisissons les infos correct")
print("Vous avez la possibilite de rechercher rapidement votre mot de passe en filtrant par nom de servie, votre nom etc...")
print("=============================================================================================")

print("Que souhaitez vous faire? entrez juste le numero correspondant a votre desir")


while true:
    print(f"\n1.(Enregistrer un mot de passe)\n2.(Rechercher un mdp par nom de service)\n3.(Rechercher un mdp par nom d'utilisateur)\n4.(Afficher tout vos mot de passe par service) ")

    try:
        choix = int(input("Veuillez saisir un numero:"))


#Verification et Renseignement des infos perso du user
if choix == 1:
    nom = input("Veuillez saisir votre nom:\n")
    print(f"\n==== Bienvenu a nouveau  Mr/Mme {nom} ====\n")


#Renseignemen infos a enregistrer
    service = input("Veuillez saisir le nom du service:")
    user_name = input("Veuillez Saisir un nom d'utilisateur si disponible:")
    mdp= input("Veuillez saisir le mot de passe:")
    if service and mdp:
        print(f"Super !!! Vous venez de sauvegarder le mot de passe{mdp} pour le service {service}")

    else: 
      print("Erreur !!! Merci de reessayer:")


elif choix == 2 :
    print("Rechercher un mdp par nom de service")

elif choix == 3:
    print("Rechercher un mdp par nom d'utilisateur")

elif choix == 4:
    print("Afficher tout vos mot de passe par service")

else:
    print("Erreur veuillez choisir un chiffre valide")

  
   

