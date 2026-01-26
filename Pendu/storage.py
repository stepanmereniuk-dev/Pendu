import os

FICHIER_MOTS = "mots.txt"
FICHIER_SCORES = "scores.txt"

# Au moins 15 mots comme demandé dans les consignes
MOTS_DEFAUT = [
    "python", "ordinateur", "clavier", "souris", "ecran",
    "programme", "variable", "fonction", "boucle", "liste",
    "dictionnaire", "fichier", "terminal", "internet", "reseau"
]

def charger_mots():
    """Charge les mots depuis mots.txt, crée le fichier si absent"""
    if not os.path.exists(FICHIER_MOTS):
        with open(FICHIER_MOTS, 'w', encoding='utf-8') as f:
            for mot in MOTS_DEFAUT:
                f.write(mot + '\n')
        return MOTS_DEFAUT.copy()
    
    with open(FICHIER_MOTS, 'r', encoding='utf-8') as f:
        mots = [ligne.strip().lower() for ligne in f if ligne.strip()]
    return mots

def ajouter_mot(nouveau_mot):
    """Ajoute un nouveau mot dans mots.txt"""
    nouveau_mot = nouveau_mot.lower().strip()
    
    # Validation : longueur >= 3
    if len(nouveau_mot) < 3:
        return False, "Le mot doit contenir au moins 3 lettres"
    
    # Validation : alphabétique sans espaces
    if not nouveau_mot.isalpha():
        return False, "Seulement des lettres (pas d'espaces ni accents)"
    
    # Vérifier doublon
    mots_existants = charger_mots()
    if nouveau_mot in mots_existants:
        return False, "Ce mot existe deja"
    
    # Ajouter le mot
    with open(FICHIER_MOTS, 'a', encoding='utf-8') as f:
        f.write(nouveau_mot + '\n')
    
    return True, f"Mot '{nouveau_mot}' ajoute avec succes"

def sauvegarder_score(nom, score):
    """Sauvegarde un score dans scores.txt au format nom;score"""
    if not os.path.exists(FICHIER_SCORES):
        open(FICHIER_SCORES, 'w').close()
    
    with open(FICHIER_SCORES, 'a', encoding='utf-8') as f:
        f.write(f"{nom};{score}\n")

def charger_scores():
    """Charge les scores depuis scores.txt et retourne top 10 trié décroissant"""
    if not os.path.exists(FICHIER_SCORES):
        return []
    
    scores = []
    with open(FICHIER_SCORES, 'r', encoding='utf-8') as f:
        for ligne in f:
            ligne = ligne.strip()
            if ';' in ligne:
                parts = ligne.split(';')
                nom = parts[0]
                try:
                    score = int(parts[1])
                    scores.append((nom, score))
                except ValueError:
                    continue
    
    # Tri décroissant par score
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores[:10]