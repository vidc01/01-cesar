def chiffrer_lettre(lettre, cle):
    position = ord(lettre) - 65
    nouvelle = (position + cle) % 26
    return chr(nouvelle + 65)


def chiffrer(message, cle):
    resultat = ""
    for lettre in message.upper():
        if lettre.isalpha():
            resultat += chiffrer_lettre(lettre, cle)
        else:
            resultat += lettre
    return resultat


def dechiffrer(message, cle):
    return chiffrer(message, -cle)


print(chiffrer("BONJOUR", 3))
print(chiffrer("ZEBRE", 3))
print(dechiffrer("ERQMRXU", 3))
