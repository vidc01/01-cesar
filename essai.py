# Exercice 1 : afficher chaque lettre de "BONJOUR",
# en remplaçant les "O" par "*".
#
# Lancer avec : python3 essai.py

message = "BONJOUR"

# À toi : écris la boucle for ci-dessous
# (n'oublie pas les : et l'indentation de 4 espaces)

for lettre in message :
    if lettre == "O" :
        print ("*")

    else :
        print(lettre)