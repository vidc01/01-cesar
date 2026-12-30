# 01 – Chiffre de César et son cassage

Premier mini-projet de ma formation en cybersécurité et programmation : chiffrer un message avec le code de César, puis le casser sans connaître la clé.

## Objectif

Comprendre le chiffrement symétrique en le programmant, puis voir concrètement pourquoi César n'est pas sûr.

## Notions apprises

- **Chiffrement symétrique** : la même clé sert à chiffrer et à déchiffrer.
- **Principe de Kerckhoffs** : la sécurité doit reposer sur le secret de la clé, pas de l'algorithme.
- **Force brute** : César n'a que 25 clés utiles, on peut toutes les essayer en un instant.
- **Analyse de fréquence** : en français, E est la lettre la plus fréquente, ce qui trahit la clé.
- **Python** : boucles `for`, `if/else`, fonctions, `ord()` / `chr()`, modulo `%`, `range()`, `str.count()`.

## Installation

Prérequis : Python 3.

```bash
git clone https://github.com/vidc01/01-cesar.git
cd 01-cesar
```

## Utilisation

```bash
python3 cesar.py
```

Fonctions disponibles dans `cesar.py` :

| Fonction | Rôle |
|---|---|
| `chiffrer(message, cle)` | chiffre un message |
| `dechiffrer(message, cle)` | déchiffre un message |
| `force_brute(message)` | affiche les 25 déchiffrements possibles |
| `casser(message)` | trouve la clé seule grâce à l'analyse de fréquence |

## Limites

- Seules les lettres A à Z sont chiffrées (pas les accents ni les chiffres).
- L'analyse de fréquence échoue sur les messages courts ou sans E.
- **César n'offre aucune sécurité réelle** : projet purement pédagogique. Pour protéger de vraies données, on utilise un algorithme moderne comme AES.

## Crédits

Projet réalisé avec l'aide de Claude (Anthropic), dans le cadre d'une formation guidée.
