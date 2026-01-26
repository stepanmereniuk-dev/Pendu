import random
from storage import charger_mots

class Pendu:
    def __init__(self, difficulte):
        """
        Initialise une partie de pendu
        difficulte: 1 (Facile), 2 (Normal), 3 (Difficile)
        
        Erreurs autorisées selon difficulté :
        - Facile: 10 erreurs
        - Normal: 8 erreurs
        - Difficile: 6 erreurs
        """
        self.difficulte = difficulte
        
        # Définir erreurs max selon difficulté
        if difficulte == 1:
            self.erreurs_max = 10
        elif difficulte == 2:
            self.erreurs_max = 8
        else:
            self.erreurs_max = 6
        
        # Choisir mot aléatoire
        mots = charger_mots()
        self.mot_secret = random.choice(mots).lower()
        
        # État de la partie
        self.lettres_trouvees = set()
        self.lettres_proposees = set()
        self.erreurs = 0
        self.victoire = False
    
    def proposer_lettre(self, lettre):
        """
        Traite une proposition de lettre
        Retourne (succes, message)
        """
        lettre = lettre.lower()
        
        # Validation stricte : 1 seule lettre
        if len(lettre) != 1:
            return False, "Entrez une seule lettre"
        
        # Validation : alphabétique
        if not lettre.isalpha():
            return False, "Entrez uniquement des lettres"
        
        # Validation : non déjà proposée
        if lettre in self.lettres_proposees:
            return False, "Lettre deja proposee"
        
        # Traitement
        self.lettres_proposees.add(lettre)
        
        if lettre in self.mot_secret:
            # Révéler toutes les occurrences
            self.lettres_trouvees.add(lettre)
            return True, f"Bravo! La lettre '{lettre}' est dans le mot"
        else:
            # Incrémenter erreurs
            self.erreurs += 1
            return False, f"Dommage! La lettre '{lettre}' n'est pas dans le mot"
    
    def obtenir_mot_masque(self):
        """Retourne le mot avec _ pour les lettres non trouvées"""
        return ' '.join([c if c in self.lettres_trouvees else '_' for c in self.mot_secret])
    
    def est_termine(self):
        """Vérifie si la partie est terminée"""
        # Victoire : toutes les lettres trouvées
        if all(c in self.lettres_trouvees for c in self.mot_secret):
            self.victoire = True
            return True
        
        # Défaite : trop d'erreurs (pendu complet)
        if self.erreurs >= self.erreurs_max:
            self.victoire = False
            return True
        
        return False
    
    def calculer_score(self):
        """
        Calcule le score final
        
        Formule simple et cohérente :
        Score = longueur_mot × multiplicateur_difficulté + bonus_erreurs
        
        Multiplicateurs de difficulté :
        - Facile: ×10
        - Normal: ×20
        - Difficile: ×30
        
        Bonus erreurs : (erreurs_max - erreurs_faites) × 5
        Récompense la victoire, la difficulté et moins d'erreurs
        """
        if not self.victoire:
            return 0
        
        multiplicateur = {1: 10, 2: 20, 3: 30}[self.difficulte]
        bonus_erreurs = (self.erreurs_max - self.erreurs) * 5
        
        score = len(self.mot_secret) * multiplicateur + bonus_erreurs
        return score