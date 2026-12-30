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


def force_brute(message):
    for cle in range(1, 26):
        print(cle, dechiffrer(message, cle))


print(chiffrer("BONJOUR", 3))
print(chiffrer("ZEBRE", 3))
print(dechiffrer("ERQMRXU", 3))
print(chiffrer("BONJOUR", 26))

force_brute("MCLGZ EF LD NLDDP NPDLC")
