# Chiffre de César : chiffrement et déchiffrement
# Lancer avec : python3 cesar.py

ALPHABET_TAILLE = 26


def chiffrer_lettre(lettre, cle):
    """Décale UNE lettre majuscule de `cle` positions."""
    position = ord(lettre) - 65
    nouvelle = (position + cle) % 26
    return chr(nouvelle + 65)

def chiffrer(message, cle):
    """Chiffre un message entier. Écrit pour toi (code répétitif)."""
    resultat = ""
    for lettre in message.upper():          # upper() : tout en majuscules
        if lettre.isalpha():                # isalpha() : True si c'est une lettre
            resultat += chiffrer_lettre(lettre, cle)
        else:
            resultat += lettre              # espaces, ponctuation : inchangés
    return resultat


def dechiffrer(message, cle):
    """Déchiffre un message."""
    # 🟢 À toi (plus tard) : une seule ligne suffit !
    pass


# --- Tests ---
print(chiffrer("BONJOUR", 3))        # attendu : ERQMRXU
print(chiffrer("ZEBRE", 3))          # attendu : CHEUH  (Z reboucle sur C)
print(dechiffrer("ERQMRXU", 3))      # attendu : BONJOUR
