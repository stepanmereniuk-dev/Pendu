import pygame
import sys
from game import Pendu
from storage import ajouter_mot, sauvegarder_score, charger_scores

# Initialisation Pygame
pygame.init()

# Constantes fenêtre
LARGEUR = 900
HAUTEUR = 700
FPS = 30

# Couleurs
BLANC = (255, 255, 255)
NOIR = (0, 0, 0)
GRIS = (200, 200, 200)
GRIS_FONCE = (100, 100, 100)
BLEU = (70, 130, 220)
VERT = (50, 200, 50)
ROUGE = (220, 50, 50)
ORANGE = (255, 165, 0)

# Création fenêtre
ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("Jeu du Pendu")
horloge = pygame.time.Clock()

# Polices
font_titre = pygame.font.Font(None, 80)
font_normal = pygame.font.Font(None, 40)
font_petit = pygame.font.Font(None, 30)

# Variables globales
partie = None
nom_joueur = ""
ecran_actuel = "menu"
message_info = ""
saisie_texte = ""

def dessiner_bouton(x, y, largeur, hauteur, texte, couleur):
    """Dessine un bouton cliquable et retourne True si cliqué"""
    souris = pygame.mouse.get_pos()
    clic = pygame.mouse.get_pressed()
    
    # Effet survol
    if x < souris[0] < x + largeur and y < souris[1] < y + hauteur:
        pygame.draw.rect(ecran, couleur, (x, y, largeur, hauteur))
        if clic[0] == 1:
            return True
    else:
        couleur_foncee = tuple(max(0, c - 30) for c in couleur)
        pygame.draw.rect(ecran, couleur_foncee, (x, y, largeur, hauteur))
    
    # Bordure
    pygame.draw.rect(ecran, NOIR, (x, y, largeur, hauteur), 3)
    
    # Texte centré
    texte_surface = font_normal.render(texte, True, BLANC)
    texte_rect = texte_surface.get_rect(center=(x + largeur//2, y + hauteur//2))
    ecran.blit(texte_surface, texte_rect)
    
    return False

def dessiner_pendu(erreurs, erreurs_max):
    """Dessine le pendu selon nombre d'erreurs"""
    x, y = 150, 200
    
    # Potence (toujours visible)
    pygame.draw.line(ecran, NOIR, (x, y + 250), (x + 150, y + 250), 5)
    pygame.draw.line(ecran, NOIR, (x + 50, y + 250), (x + 50, y), 5)
    pygame.draw.line(ecran, NOIR, (x + 50, y), (x + 150, y), 5)
    pygame.draw.line(ecran, NOIR, (x + 150, y), (x + 150, y + 50), 5)
    
    # Calcul progression (0 à 6 étapes)
    progression = min(int(erreurs * 6 / erreurs_max), 6)
    
    # Dernier état = pendu complet
    if progression >= 1:
        pygame.draw.circle(ecran, NOIR, (x + 150, y + 80), 30, 3)
    
    if progression >= 2:
        pygame.draw.line(ecran, NOIR, (x + 150, y + 110), (x + 150, y + 180), 5)
    
    if progression >= 3:
        pygame.draw.line(ecran, NOIR, (x + 150, y + 130), (x + 120, y + 160), 5)
    
    if progression >= 4:
        pygame.draw.line(ecran, NOIR, (x + 150, y + 130), (x + 180, y + 160), 5)
    
    if progression >= 5:
        pygame.draw.line(ecran, NOIR, (x + 150, y + 180), (x + 120, y + 230), 5)
    
    if progression >= 6:
        pygame.draw.line(ecran, NOIR, (x + 150, y + 180), (x + 180, y + 230), 5)

def afficher_clavier():
    """Affiche le clavier visuel (juste pour voir les lettres déjà jouées)"""
    lettres = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    
    x_debut = 50
    y_debut = 500
    taille = 45
    espacement = 5
    lettres_par_ligne = 13
    
    for i, lettre in enumerate(lettres):
        ligne = i // lettres_par_ligne
        colonne = i % lettres_par_ligne
        
        x = x_debut + colonne * (taille + espacement)
        y = y_debut + ligne * (taille + espacement)
        
        # Couleur selon état
        if partie and lettre.lower() in partie.lettres_proposees:
            if lettre.lower() in partie.lettres_trouvees:
                couleur = VERT
            else:
                couleur = ROUGE
        else:
            couleur = GRIS
        
        pygame.draw.rect(ecran, couleur, (x, y, taille, taille))
        pygame.draw.rect(ecran, NOIR, (x, y, taille, taille), 2)
        
        texte = font_petit.render(lettre, True, NOIR)
        texte_rect = texte.get_rect(center=(x + taille//2, y + taille//2))
        ecran.blit(texte, texte_rect)

def ecran_menu():
    """Menu principal : Jouer / Ajouter un mot / Voir scores / Quitter"""
    global ecran_actuel
    
    ecran.fill(BLANC)
    
    # Titre
    titre = font_titre.render("JEU DU PENDU", True, BLEU)
    titre_rect = titre.get_rect(center=(LARGEUR//2, 100))
    ecran.blit(titre, titre_rect)
    
    # Menu avec 4 options
    if dessiner_bouton(300, 230, 300, 70, "JOUER", VERT):
        pygame.time.wait(200)
        ecran_actuel = "saisie_nom"
    
    if dessiner_bouton(300, 320, 300, 70, "AJOUTER UN MOT", ORANGE):
        pygame.time.wait(200)
        ecran_actuel = "ajouter_mot"
    
    if dessiner_bouton(300, 410, 300, 70, "VOIR SCORES", BLEU):
        pygame.time.wait(200)
        ecran_actuel = "scores"
    
    if dessiner_bouton(300, 500, 300, 70, "QUITTER", ROUGE):
        pygame.quit()
        sys.exit()

def ecran_saisie_nom():
    """Demander nom joueur"""
    global ecran_actuel, nom_joueur, saisie_texte
    
    ecran.fill(BLANC)
    
    titre = font_normal.render("Entrez votre nom:", True, NOIR)
    titre_rect = titre.get_rect(center=(LARGEUR//2, 200))
    ecran.blit(titre, titre_rect)
    
    # Zone de saisie
    pygame.draw.rect(ecran, GRIS, (250, 280, 400, 60))
    pygame.draw.rect(ecran, NOIR, (250, 280, 400, 60), 3)
    
    texte = font_normal.render(saisie_texte, True, NOIR)
    ecran.blit(texte, (260, 295))
    
    # Instruction
    info = font_petit.render("Appuyez sur ENTREE pour valider", True, GRIS_FONCE)
    info_rect = info.get_rect(center=(LARGEUR//2, 370))
    ecran.blit(info, info_rect)
    
    # Bouton valider (optionnel, on peut aussi juste faire Entrée)
    if dessiner_bouton(350, 420, 200, 60, "VALIDER", VERT):
        if saisie_texte.strip():
            nom_joueur = saisie_texte.strip()
            saisie_texte = ""
            ecran_actuel = "difficulte"
            pygame.time.wait(200)

def ecran_difficulte():
    """Choix de difficulté : au moins 3 niveaux"""
    global ecran_actuel, partie
    
    ecran.fill(BLANC)
    
    titre = font_normal.render("Choisissez la difficulte:", True, NOIR)
    titre_rect = titre.get_rect(center=(LARGEUR//2, 150))
    ecran.blit(titre, titre_rect)
    
    # 3 niveaux
    if dessiner_bouton(300, 250, 300, 70, "FACILE (10 erreurs)", VERT):
        partie = Pendu(1)
        ecran_actuel = "jeu"
        pygame.time.wait(200)
    
    if dessiner_bouton(300, 340, 300, 70, "NORMAL (8 erreurs)", ORANGE):
        partie = Pendu(2)
        ecran_actuel = "jeu"
        pygame.time.wait(200)
    
    if dessiner_bouton(300, 430, 300, 70, "DIFFICILE (6 erreurs)", ROUGE):
        partie = Pendu(3)
        ecran_actuel = "jeu"
        pygame.time.wait(200)

def ecran_jeu():
    """Écran de jeu principal - SAISIE AU CLAVIER"""
    global ecran_actuel, partie, message_info
    
    ecran.fill(BLANC)
    
    # Nom joueur
    titre = font_normal.render(f"Joueur: {nom_joueur}", True, NOIR)
    ecran.blit(titre, (20, 20))
    
    # Infos
    infos = font_petit.render(f"Erreurs: {partie.erreurs}/{partie.erreurs_max}", True, NOIR)
    ecran.blit(infos, (20, 60))
    
    # Dessiner le pendu
    dessiner_pendu(partie.erreurs, partie.erreurs_max)
    
    # Mot masqué
    mot = font_titre.render(partie.obtenir_mot_masque(), True, BLEU)
    mot_rect = mot.get_rect(center=(LARGEUR//2, 350))
    ecran.blit(mot, mot_rect)
    
    # Instruction
    instruction = font_petit.render("Tapez une lettre au clavier", True, GRIS_FONCE)
    inst_rect = instruction.get_rect(center=(LARGEUR//2, 420))
    ecran.blit(instruction, inst_rect)
    
    # Message
    if message_info:
        msg = font_petit.render(message_info, True, ORANGE)
        msg_rect = msg.get_rect(center=(LARGEUR//2, 460))
        ecran.blit(msg, msg_rect)
    
    # Afficher clavier visuel (sans clic, juste pour voir)
    afficher_clavier()
    
    # Vérifier fin
    if partie.est_termine():
        pygame.time.wait(1000)
        ecran_actuel = "fin"

def ecran_fin():
    """Écran de fin : victoire/défaite + score + option rejouer"""
    global ecran_actuel, partie, message_info
    
    ecran.fill(BLANC)
    
    if partie.victoire:
        titre = font_titre.render("VICTOIRE!", True, VERT)
        score = partie.calculer_score()
        score_texte = font_normal.render(f"Score: {score} points", True, NOIR)
        mot_texte = font_petit.render(f"Le mot etait: {partie.mot_secret}", True, GRIS_FONCE)
        sauvegarder_score(nom_joueur, score)
    else:
        titre = font_titre.render("DEFAITE!", True, ROUGE)
        score_texte = font_normal.render(f"Le mot etait: {partie.mot_secret}", True, NOIR)
        mot_texte = None
    
    titre_rect = titre.get_rect(center=(LARGEUR//2, 150))
    ecran.blit(titre, titre_rect)
    
    score_rect = score_texte.get_rect(center=(LARGEUR//2, 250))
    ecran.blit(score_texte, score_rect)
    
    if mot_texte:
        mot_rect = mot_texte.get_rect(center=(LARGEUR//2, 310))
        ecran.blit(mot_texte, mot_rect)
    
    # Boutons
    if dessiner_bouton(250, 400, 180, 60, "REJOUER", VERT):
        message_info = ""
        ecran_actuel = "difficulte"
        pygame.time.wait(200)
    
    if dessiner_bouton(470, 400, 180, 60, "MENU", BLEU):
        message_info = ""
        partie = None
        ecran_actuel = "menu"
        pygame.time.wait(200)

def ecran_scores():
    """Tableau des scores consultable (top 10 trié décroissant)"""
    global ecran_actuel
    
    ecran.fill(BLANC)
    
    titre = font_titre.render("SCORES", True, BLEU)
    titre_rect = titre.get_rect(center=(LARGEUR//2, 80))
    ecran.blit(titre, titre_rect)
    
    scores = charger_scores()
    
    # Affichage top 10
    y = 180
    for i, (nom, score) in enumerate(scores, 1):
        texte = font_normal.render(f"{i}. {nom}: {score} pts", True, NOIR)
        ecran.blit(texte, (200, y))
        y += 50
    
    if not scores:
        texte = font_normal.render("Aucun score enregistre", True, GRIS_FONCE)
        texte_rect = texte.get_rect(center=(LARGEUR//2, 300))
        ecran.blit(texte, texte_rect)
    
    if dessiner_bouton(350, 600, 200, 60, "RETOUR", BLEU):
        ecran_actuel = "menu"
        pygame.time.wait(200)

def ecran_ajouter_mot():
    """Option ajouter un mot"""
    global ecran_actuel, saisie_texte, message_info
    
    ecran.fill(BLANC)
    
    titre = font_normal.render("Ajouter un nouveau mot", True, NOIR)
    titre_rect = titre.get_rect(center=(LARGEUR//2, 150))
    ecran.blit(titre, titre_rect)
    
    # Zone de saisie
    pygame.draw.rect(ecran, GRIS, (250, 250, 400, 60))
    pygame.draw.rect(ecran, NOIR, (250, 250, 400, 60), 3)
    
    texte = font_normal.render(saisie_texte, True, NOIR)
    ecran.blit(texte, (260, 265))
    
    # Instruction
    info = font_petit.render("Tapez le mot puis ENTREE", True, GRIS_FONCE)
    info_rect = info.get_rect(center=(LARGEUR//2, 330))
    ecran.blit(info, info_rect)
    
    # Message validation
    if message_info:
        msg = font_petit.render(message_info, True, ORANGE)
        msg_rect = msg.get_rect(center=(LARGEUR//2, 380))
        ecran.blit(msg, msg_rect)
    
    # Boutons
    if dessiner_bouton(250, 450, 180, 60, "AJOUTER", VERT):
        succes, msg = ajouter_mot(saisie_texte)
        message_info = msg
        if succes:
            saisie_texte = ""
        pygame.time.wait(200)
    
    if dessiner_bouton(470, 450, 180, 60, "RETOUR", BLEU):
        saisie_texte = ""
        message_info = ""
        ecran_actuel = "menu"
        pygame.time.wait(200)

# Boucle principale du jeu
en_cours = True
while en_cours:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            en_cours = False
        
        # Gestion saisie texte au clavier
        if event.type == pygame.KEYDOWN:
            # Saisie nom et ajout mot
            if ecran_actuel in ["saisie_nom", "ajouter_mot"]:
                if event.key == pygame.K_BACKSPACE:
                    saisie_texte = saisie_texte[:-1]
                elif event.key == pygame.K_RETURN:
                    if ecran_actuel == "saisie_nom":
                        if saisie_texte.strip():
                            nom_joueur = saisie_texte.strip()
                            saisie_texte = ""
                            ecran_actuel = "difficulte"
                    elif ecran_actuel == "ajouter_mot":
                        succes, msg = ajouter_mot(saisie_texte)
                        message_info = msg
                        if succes:
                            saisie_texte = ""
                elif len(saisie_texte) < 20:
                    if event.unicode.isalpha() or (ecran_actuel == "saisie_nom" and event.unicode == " "):
                        saisie_texte += event.unicode
            
            # Saisie lettre pendant le jeu - ICI LE CHANGEMENT PRINCIPAL
            elif ecran_actuel == "jeu" and partie:
                if event.unicode.isalpha():
                    lettre = event.unicode.lower()
                    succes, msg = partie.proposer_lettre(lettre)
                    message_info = msg
    
    # Affichage selon écran actuel
    if ecran_actuel == "menu":
        ecran_menu()
    elif ecran_actuel == "saisie_nom":
        ecran_saisie_nom()
    elif ecran_actuel == "difficulte":
        ecran_difficulte()
    elif ecran_actuel == "jeu":
        ecran_jeu()
    elif ecran_actuel == "fin":
        ecran_fin()
    elif ecran_actuel == "scores":
        ecran_scores()
    elif ecran_actuel == "ajouter_mot":
        ecran_ajouter_mot()
    
    pygame.display.flip()
    horloge.tick(FPS)

pygame.quit()
sys.exit()