import math
import copy
from collections import Counter

# --- Constantes ---
TAILLE = 4  # 4x4 taille du plateau
typesPieces = {
    1: {'R':5, 'T':4, 'C':3, 'F':2  },  # Reine, Tour, Cavalier, Fou
    2: {'T':4, 'C':3, 'F':2, 'P':1 },  # Tour, Cavalier, Fou, Pion
    3: {'K':10, 'T':4, 'C':3, 'F':2}  # Roi, Tour, Cavalier, Fou
}

# --- Fonctions utilitaires ---
def nouveauJeu():
    """Construit un jeu vide (une matrice)"""
    return [['.' for _ in range(TAILLE)] for _ in range(TAILLE)]

def affiche(jeu):
    """Permet d'afficher un jeu avec couleurs et indices"""
    
    # Codes couleur ANSI
    ROUGE = '\033[91m'      # Pour les majuscules
    BLEU = '\033[94m'       # Pour les minuscules
    RESET = '\033[0m'       # Pour reset la couleur
    GRIS = '\033[90m'       # Pour les indices
    
    print("Voici le jeu en cours")
    
    # Affichage de l'en-tête avec les lettres des colonnes
    print("    ", end="")  # Espacement pour aligner avec les numéros de ligne
    for col in range(TAILLE):
        print(f" {GRIS}{chr(65 + col)}{RESET} ", end="")  # A, B, C, D...
    print()
    
    # Affichage du plateau avec numéros de ligne
    for i in range(TAILLE):
        print(f"{GRIS}{i}{RESET}   ", end="")  # Numéro de ligne
        for j in range(TAILLE):
            case = jeu[i][j]
            if case.isupper():
                # Majuscules en rouge
                print(f" {ROUGE}{case}{RESET} ", end="")
            elif case.islower():
                # Minuscules en bleu
                print(f" {BLEU}{case}{RESET} ", end="")
            else:
                # Autres caractères (comme '.') sans couleur
                print(f" {case} ", end="")
        print()  # Nouvelle ligne après chaque rangée
    
    print("------")

def afficheMatrice():
    """Présente la matrice des coups"""
    print("Voici les emplacements sur le plateau")
    print("------")
    for i in range(TAILLE):
        ligne = ""
        for j in range(TAILLE):
            ligne += f" {chr(ord('A') + j)}{i} "
        print(ligne)
    print("------")

def lettreEnColonne(lettre):
    """Converti les lettres correspondantes au numéro d'une colonne"""
    return ord(lettre) - ord('A')

def coupConnue(coup):
    """Vérifie que le coup soit bien conforme au format"""
    if len(coup) != 2:
        return False
    col, row = coup[0], coup[1]
    return col in [chr(ord('A') + i) for i in range(TAILLE)] and row in [str(i) for i in range(TAILLE)]

def coupPossiblePlacement(jeu, i, j):
    """Vérifie que la case soit disponible lors du placement d'une pièce"""
    return jeu[i][j] == "."

def aDesCoupsLegaux(jeu, joueur):
    """Vérifie si le joueur a au moins un coup légal"""
    pieces = obtenirPiecesJoueur(jeu, joueur)
    for x, y, p in pieces:
        mouvements = obtenirMouvementsPossibles(jeu, x, y, p)
        for nx, ny in mouvements:
            nouveau = jouerMouvement(copy.deepcopy(jeu), x, y, nx, ny)
            pos = trouverRoi(nouveau, joueur)
            if pos and not estEnEchec(nouveau, pos):
                return True
    return False


def jouerPlacement(jeu, i, j, joueur, piece):
    """Place la pièce sur le plateau (minuscule pour la machine et majuscule pour nous)"""
    nouveauJeu = copy.deepcopy(jeu)
    if joueur == "O":
        nouveauJeu[i][j] = piece.lower()
    else : 
        nouveauJeu[i][j] = piece
    return nouveauJeu

def piecesRestantesJoueur(jeu, regle, joueur):
    """Calcule quelles pièces il reste à placer pour un joueur donné"""
    pieces_total = typesPieces[regle]
    pieces_placees = []
    
    # Compter les pièces déjà placées par ce joueur
    for i in range(TAILLE):
        for j in range(TAILLE):
            case = jeu[i][j]
            if case == '.':
                continue
            if (joueur == 'O' and case.islower()) or (joueur == 'X' and case.isupper()):
                pieces_placees.append(case.upper())
    
    # Calculer ce qui reste à placer
    pieces_restantes = []
    pieces_count = Counter(pieces_placees)
    
    for piece in pieces_total:
        if pieces_count[piece] == 0:  # Pièce pas encore placée
            pieces_restantes.append(piece)
    
    return pieces_restantes

def evalPlacement(jeu, regle):
    """Évalue la qualité d'un placement selon différents critères stratégiques"""
    valeurs = typesPieces[regle]
    score_X = 0
    score_O = 0

    # Positions stratégiques
    positions_centrales = [(1,1), (1,2), (2,1), (2,2)]
    positions_bords = [(0,1), (0,2), (1,0), (1,3), (2,0), (2,3), (3,1), (3,2)]
    positions_coins = [(0,0), (0,3), (3,0), (3,3)]

    for i in range(TAILLE):
        for j in range(TAILLE):
            case = jeu[i][j]
            if case == '.':
                continue
                
            # Déterminer le joueur et la pièce
            if case.islower():
                joueur = 'O'
                piece = case.upper()
            else:
                joueur = 'X'
                piece = case
            
            valeur_base = valeurs.get(piece, 0)
            
            # Bonus de position selon le type de pièce
            bonus_position = 0
            if piece == 'R':  # Reine
                if (i, j) in positions_centrales:
                    bonus_position = 3
                elif (i, j) in positions_bords:
                    bonus_position = 1
            elif piece == 'T':  # Tour
                if (i, j) in positions_centrales or (i, j) in positions_bords:
                    bonus_position = 2
            elif piece == 'F':  # Fou
                if (i, j) in positions_centrales:
                    bonus_position = 2
            elif piece == 'C':  # Cavalier
                if (i, j) in positions_centrales:
                    bonus_position = 3
                elif (i, j) in positions_coins:
                    bonus_position = -2
            elif piece == 'K':  # Roi
                if (i, j) in positions_coins:
                    bonus_position = 2
            elif piece == 'P':  # Pion
                if (i, j) in positions_centrales:
                    bonus_position = 1

            # Bonus de contrôle territorial
            controle = 0
            mouvements = obtenirMouvementsPossibles(jeu, i, j, piece)
            controle = len(mouvements) * 0.5
            
            score_final = valeur_base + bonus_position + controle
            
            if joueur == 'X':
                score_X += score_final
            else:
                score_O += score_final

    return score_O - score_X

def trouverRoi(jeu, joueur):
    """Trouve la position du roi d'un joueur"""
    for i in range(TAILLE):
        for j in range(TAILLE):
            case = jeu[i][j]
            if (joueur == 'X' and case == 'K') or (joueur == 'O' and case == 'k'):
                return (i, j)
    return None

def estEnEchec(jeu, joueur):
    """Vérifie si le roi d'un joueur est en échec"""
    roi_pos = trouverRoi(jeu, joueur)
    if not roi_pos:
        return False

    roi_x, roi_y = roi_pos
    adversaire = 'O' if joueur == 'X' else 'X'

    # Vérifier si une pièce adverse peut attaquer le roi
    for i in range(TAILLE):
        for j in range(TAILLE):
            case = jeu[i][j]
            if case == '.':
                continue

            # Vérifier si c'est une pièce de l'adversaire
            if (adversaire == 'X' and case.isupper()) or (adversaire == 'O' and case.islower()):
                piece_type = case.upper()
                mouvements = obtenirMouvementsPossibles(jeu, i, j, piece_type)
                if (roi_x, roi_y) in mouvements:
                    return True

    return False

def placementValide(jeu, i, j, joueur, piece, regle):
    """Vérifie si un placement est valide selon les règles"""
    if not coupPossiblePlacement(jeu, i, j):
        return False
    
    # Si ce n'est pas la règle 3, le placement est valide
    if regle != 3:
        return True
    
    # Simuler le placement
    jeu_test = jouerPlacement(jeu, i, j, joueur, piece)
    
    # Vérifier que le placement ne met pas le roi adverse en échec
    adversaire = 'O' if joueur == 'X' else 'X'
    if estEnEchec(jeu_test, adversaire):
        return False
    
    # Si on place un roi, vérifier qu'il ne se met pas en échec
    if piece == 'K' and estEnEchec(jeu_test, joueur):
        return False
    
    return True

def peutSortirDEchec(jeu, joueur, pos_reine):
    """Vérifie si la Reine-Roi peut sortir d’échec"""
    x, y = pos_reine
    mouvements = obtenirMouvementsPossibles(jeu, x, y, joueur)
    for nx, ny in mouvements:
        nouveau = jouerMouvement(copy.deepcopy(jeu), x, y, nx, ny)
        if not estEnEchec(nouveau, joueur):
            return True
    return False

def meilleurCoupMachine(jeu, regle):
    """Trouve le meilleur coup pour la machine avec une évaluation plus intelligente"""
    pieces_restantes = piecesRestantesJoueur(jeu, regle, 'O')
    
    if not pieces_restantes:
        return None, None
        
    meilleur_score = -math.inf
    meilleur_coup = None
    meilleure_piece = None
    
    # Tester chaque pièce restante à chaque position
    for piece in pieces_restantes:
        for i in range(TAILLE):
            for j in range(TAILLE):
                if placementValide(jeu, i, j, 'O', piece, regle):
                    # Simuler le placement
                    jeu_test = jouerPlacement(jeu, i, j, 'O', piece)
                    score = evalPlacement(jeu_test, regle)
                    
                    if score > meilleur_score:
                        meilleur_score = score
                        meilleur_coup = (i, j)
                        meilleure_piece = piece
    
    return meilleur_coup, meilleure_piece

# --- Fonctions de mouvement ---
def obtenirMouvementsPossibles(jeu, x, y, piece_type):
    """Retourne tous les mouvements possibles pour une pièce donnée"""
    mouvements = []
    
    if piece_type == 'R':  # Reine
        # Mouvements horizontaux, verticaux et diagonaux
        directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]
        for dx, dy in directions:
            for distance in range(1, TAILLE):
                nx, ny = x + dx*distance, y + dy*distance
                if 0 <= nx < TAILLE and 0 <= ny < TAILLE:
                    if jeu[nx][ny] == '.':
                        mouvements.append((nx, ny))
                    else:
                        # Peut capturer une pièce adverse
                        case_dest = jeu[nx][ny]
                        case_orig = jeu[x][y]
                        if (case_orig.islower() and case_dest.isupper()) or (case_orig.isupper() and case_dest.islower()):
                            mouvements.append((nx, ny))
                        break
                else:
                    break
    
    elif piece_type == 'T':  # Tour
        directions = [(-1,0), (1,0), (0,-1), (0,1)]
        for dx, dy in directions:
            for distance in range(1, TAILLE):
                nx, ny = x + dx*distance, y + dy*distance
                if 0 <= nx < TAILLE and 0 <= ny < TAILLE:
                    if jeu[nx][ny] == '.':
                        mouvements.append((nx, ny))
                    else:
                        case_dest = jeu[nx][ny]
                        case_orig = jeu[x][y]
                        if (case_orig.islower() and case_dest.isupper()) or (case_orig.isupper() and case_dest.islower()):
                            mouvements.append((nx, ny))
                        break
                else:
                    break
    
    elif piece_type == 'F':  # Fou
        directions = [(-1,-1), (-1,1), (1,-1), (1,1)]
        for dx, dy in directions:
            for distance in range(1, TAILLE):
                nx, ny = x + dx*distance, y + dy*distance
                if 0 <= nx < TAILLE and 0 <= ny < TAILLE:
                    if jeu[nx][ny] == '.':
                        mouvements.append((nx, ny))
                    else:
                        case_dest = jeu[nx][ny]
                        case_orig = jeu[x][y]
                        if (case_orig.islower() and case_dest.isupper()) or (case_orig.isupper() and case_dest.islower()):
                            mouvements.append((nx, ny))
                        break
                else:
                    break
    
    elif piece_type == 'C':  # Cavalier
        mouvements_cavalier = [(-2,-1), (-2,1), (-1,-2), (-1,2), (1,-2), (1,2), (2,-1), (2,1)]
        for dx, dy in mouvements_cavalier:
            nx, ny = x + dx, y + dy
            if 0 <= nx < TAILLE and 0 <= ny < TAILLE:
                if jeu[nx][ny] == '.':
                    mouvements.append((nx, ny))
                else:
                    case_dest = jeu[nx][ny]
                    case_orig = jeu[x][y]
                    if (case_orig.islower() and case_dest.isupper()) or (case_orig.isupper() and case_dest.islower()):
                        mouvements.append((nx, ny))
    
    elif piece_type == 'K':  # Roi
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < TAILLE and 0 <= ny < TAILLE:
                case_dest = jeu[nx][ny]
                case_orig = jeu[x][y]
                # Vérifie si la case est vide ou contient une pièce adverse
                if case_dest == '.' or (case_orig.islower() != case_dest.islower()):
                    # Simule le mouvement
                    nouveau_jeu = copy.deepcopy(jeu)
                    nouveau_jeu[nx][ny] = case_orig
                    nouveau_jeu[x][y] = '.'
                    joueur = 'X' if case_orig.isupper() else 'O'
                    # Vérifie que le roi ou la reine-roi ne se met pas en échec
                    if not estEnEchec(nouveau_jeu, (nx, ny)):
                        mouvements.append((nx, ny))

    elif piece_type == 'P':  
        directions_avance = [-1, 1]  # Peut avancer vers le haut et vers le bas
        case_orig = jeu[x][y]

        for direction in directions_avance:
            # Avancer d'une case tout droit
            nx, ny = x + direction, y
            if 0 <= nx < TAILLE and jeu[nx][ny] == '.':
                mouvements.append((nx, ny))

                # Double pas depuis lignes de départ personnalisées : 0 et 3
                if (x == 0 and direction == 1) or (x == 3 and direction == -1):
                    nx2 = x + 2 * direction
                    if 0 <= nx2 < TAILLE and jeu[nx2][ny] == '.':
                        mouvements.append((nx2, ny))

            # Captures diagonales dans cette direction
            for dy in [-1, 1]:
                cx, cy = x + direction, y + dy
                if 0 <= cx < TAILLE and 0 <= cy < TAILLE:
                    case_dest = jeu[cx][cy]
                    if case_dest != '.' and (
                            (case_orig.islower() and case_dest.isupper()) or
                            (case_orig.isupper() and case_dest.islower())
                    ):
                        mouvements.append((cx, cy))

    return mouvements

def jouerMouvement(jeu, x1, y1, x2, y2):
    """Effectue un mouvement sur le plateau"""
    nouveau_jeu = copy.deepcopy(jeu)
    piece = nouveau_jeu[x1][y1]
    nouveau_jeu[x2][y2] = piece
    nouveau_jeu[x1][y1] = '.'
    return nouveau_jeu

def obtenirPiecesJoueur(jeu, joueur):
    """Retourne toutes les pièces d'un joueur avec leurs positions"""
    pieces = []
    for i in range(TAILLE):
        for j in range(TAILLE):
            case = jeu[i][j]
            if case != '.':
                if (joueur == 'O' and case.islower()) or (joueur == 'X' and case.isupper()):
                    pieces.append((i, j, case.upper()))
    return pieces

def evalMouvement(jeu, regle):
    """Évalue un état de jeu pendant la phase de mouvement"""
    valeurs = typesPieces[regle]
    score_X = 0
    score_O = 0
    
    # Compter les pièces et évaluer les positions
    for i in range(TAILLE):
        for j in range(TAILLE):
            case = jeu[i][j]
            if case == '.':
                continue
                
            if case.islower():
                joueur = 'O'
                piece = case.upper()
            else:
                joueur = 'X'
                piece = case
            
            valeur = valeurs.get(piece, 0)
            
            # Bonus pour mobilité
            mouvements = obtenirMouvementsPossibles(jeu, i, j, piece)
            bonus_mobilite = len(mouvements) * 0.3
            
            # Position centrale bonus
            if 1 <= i <= 2 and 1 <= j <= 2:
                bonus_position = 1
            else:
                bonus_position = 0
                
            score_total = valeur + bonus_mobilite + bonus_position
            
            if joueur == 'X':
                score_X += score_total
            else:
                score_O += score_total
    
    return score_O - score_X

def meilleurMouvementMachine(jeu, regle, profondeur=3):
    """Trouve le meilleur mouvement pour la machine avec minimax"""
    def minimax(jeu, profondeur, alpha, beta, maximisant):
        if profondeur == 0 or jeuTermine(jeu, regle)[0]:
            return evalMouvement(jeu, regle), None
        
        if maximisant:  # Tour de la machine (O)
            max_eval = -math.inf
            meilleur_mouvement = None
            
            pieces = obtenirPiecesJoueur(jeu, 'O')
            for x, y, piece_type in pieces:
                mouvements = obtenirMouvementsPossibles(jeu, x, y, piece_type)
                for nx, ny in mouvements:
                    nouveau_jeu = jouerMouvement(jeu, x, y, nx, ny)
                    eval_score, _ = minimax(nouveau_jeu, profondeur-1, alpha, beta, False)
                    
                    if eval_score > max_eval:
                        max_eval = eval_score
                        meilleur_mouvement = ((x, y), (nx, ny))
                    
                    alpha = max(alpha, eval_score)
                    if beta <= alpha:
                        break
            
            return max_eval, meilleur_mouvement
        
        else:  # Tour du joueur humain (X)
            min_eval = math.inf
            meilleur_mouvement = None
            
            pieces = obtenirPiecesJoueur(jeu, 'X')
            for x, y, piece_type in pieces:
                mouvements = obtenirMouvementsPossibles(jeu, x, y, piece_type)
                for nx, ny in mouvements:
                    nouveau_jeu = jouerMouvement(jeu, x, y, nx, ny)
                    eval_score, _ = minimax(nouveau_jeu, profondeur-1, alpha, beta, True)
                    
                    if eval_score < min_eval:
                        min_eval = eval_score
                        meilleur_mouvement = ((x, y), (nx, ny))
                    
                    beta = min(beta, eval_score)
                    if beta <= alpha:
                        break
            
            return min_eval, meilleur_mouvement
    
    _, mouvement = minimax(jeu, profondeur, -math.inf, math.inf, True)
    return mouvement

# --- Conditions de victoire ---
def jeuTermine(jeu, regle):
    """Vérifie si le jeu est terminé selon les règles"""
    if regle == 1:
        return regle1_victoire(jeu)
    elif regle == 2:
        return regle2_victoire(jeu)
    elif regle == 3:
        return regle3_victoire(jeu)
    return False, None

def regle1_victoire(jeu):
    """Règle 1: Garder la dernière pièce sur le plateau"""
    pieces_X = []
    pieces_O = []
    
    for i in range(TAILLE):
        for j in range(TAILLE):
            case = jeu[i][j]
            if case != '.':
                if case.isupper():
                    pieces_X.append((case, typesPieces[1].get(case, 0)))
                else:
                    pieces_O.append((case.upper(), typesPieces[1].get(case.upper(), 0)))
    
    if len(pieces_X) == 1 and len(pieces_O) == 1:
        # Comparer les valeurs
        val_X = pieces_X[0][1]
        val_O = pieces_O[0][1]
        if val_X > val_O:
            return True, 'X'
        elif val_O > val_X:
            return True, 'O'
    elif len(pieces_X) == 0:
        return True, 'O'
    elif len(pieces_O) == 0:
        return True, 'X'
    
    return False, None

def regle2_victoire(jeu):
    """Règle 2: Prendre toutes les pièces adverses"""
    pieces_X = 0
    pieces_O = 0
    
    for i in range(TAILLE):
        for j in range(TAILLE):
            case = jeu[i][j]
            if case != '.':
                if case.isupper():
                    pieces_X += 1
                else:
                    pieces_O += 1
    
    if pieces_X == 0:
        return True, 'O'
    elif pieces_O == 0:
        return True, 'X'
    
    return False, None

def regle3_victoire(jeu):
    """Règle 3 : Mettre la Reine-Roi en échec et mat, pat, ou compter la valeur après 5 coups sans prise"""
    # Trouver les positions des Reine-Rois
    pos_X = trouverRoi(jeu, 'X')
    pos_O = trouverRoi(jeu, 'O')

    if pos_X is None:
        return True, 'O'
    if pos_O is None:
        return True, 'X'

    # Vérifier échec et mat ou pat
    if estEnEchec(jeu, pos_X):
        if not peutSortirDEchec(jeu, 'X', pos_X):
            return True, 'O'
    elif not aDesCoupsLegaux(jeu, 'X'):
        return True, 'O'  # Pat de X

    if estEnEchec(jeu, pos_O):
        if not peutSortirDEchec(jeu, 'O', pos_O):
            return True, 'X'
    elif not aDesCoupsLegaux(jeu, 'O'):
        return True, 'X'  # Pat de O

    return False, None


def compterDeplacementsSansPrise(jeu_initial, jeu_actuel):
    """Compte le nombre de déplacements sans prise"""
    # Simplification: on compte les tours
    return 0

# --- Fonction principale ---
def jouerPartie():
    """Fonction principale du jeu"""
    print("=== JEU D'ÉCHECS 4x4 ===")
    regle = int(input("Veuillez choisir une règle (1, 2 ou 3) : "))
    
    # Choix du joueur qui commence
    print("\nQui commence ?")
    print("1. Vous (X)")
    print("2. Machine (O)")
    choix_debut = int(input("Votre choix (1 ou 2) : "))
    joueur_debut = 'X' if choix_debut == 1 else 'O'
    
    jeu = nouveauJeu()
    deplacements_sans_prise = 0
    
    print("\n=== PHASE 1 : PLACEMENT ===")
    
    # Phase de placement
    tour_placement = joueur_debut
    
    while True:
        pieces_X = piecesRestantesJoueur(jeu, regle, 'X')
        pieces_O = piecesRestantesJoueur(jeu, regle, 'O')
        
        if not pieces_X and not pieces_O:
            break
        
        if tour_placement == 'X':
            # Tour du joueur humain
            if pieces_X:
                print(f"\nVotre tour - Pièces restantes : {', '.join(pieces_X)}")
                while True:
                    piece = input("Quelle pièce placer ? ").strip().upper()
                    if piece in pieces_X:
                        break
                    print("Pièce invalide!")
                
                placement_valide = False
                while not placement_valide:
                    afficheMatrice()
                    affiche(jeu)
                    coup = input("Où placer ? (ex: A0) ").strip().upper()
                    if coupConnue(coup):
                        i = int(coup[1])
                        j = lettreEnColonne(coup[0])
                        if placementValide(jeu, i, j, "X", piece, regle):
                            jeu = jouerPlacement(jeu, i, j, "X", piece)
                            print(f"Vous placez {piece} en {coup}")
                            placement_valide = True
                        else:
                            if regle == 3:
                                print("Placement interdit ! Ce placement mettrait un roi en échec.")
                            else:
                                print("Position invalide!")
                    else:
                        print("Format de coup invalide!")
            tour_placement = 'O'
        
        else:
            # Tour de la machine
            if pieces_O:
                coup, piece = meilleurCoupMachine(jeu, regle)
                if coup and piece:
                    i, j = coup
                    jeu = jouerPlacement(jeu, i, j, "O", piece)
                    print(f"Machine place {piece} en {chr(ord('A') + j)}{i}")
                else:
                    print("La machine ne peut pas placer de pièce!")
            tour_placement = 'X'
        affiche(jeu)

    print("\n=== PHASE 2 : MOUVEMENT ===")
    affiche(jeu)
    
    # Phase de mouvement
    tour = joueur_debut
    
    while True:
        termine, gagnant = jeuTermine(jeu, regle)
        if termine:
            if gagnant == 'X':
                print(" Vous avez gagné !")
            else:
                print(" La machine a gagné !")
            break
        
        # Vérifier la règle des 5 mouvements sans prise
        if deplacements_sans_prise >= 5:
            print("Partie nulle : 5 déplacements sans prise")
            break
        
        if tour == 'X':
            # Tour du joueur humain
            print(f"\nTour {tour} - Vos pièces :")
            pieces = obtenirPiecesJoueur(jeu, 'X')
            for i, (x, y, piece) in enumerate(pieces):
                print(f"{i+1}. {piece} en {chr(ord('A') + y)}{x}")
            
            while True:
                try:
                    choix = int(input("Choisir pièce (numéro) : ")) - 1
                    if 0 <= choix < len(pieces):
                        x, y, piece_type = pieces[choix]
                        break
                except:
                    pass
                print("Choix invalide!")
            
            mouvements = obtenirMouvementsPossibles(jeu, x, y, piece_type)
            if not mouvements:
                print("Aucun mouvement possible pour cette pièce!")
                continue
            
            print("Mouvements possibles :")
            for i, (nx, ny) in enumerate(mouvements):
                capture = "CAPTURE" if jeu[nx][ny] != '.' else ""
                print(f"{i+1}. {chr(ord('A') + ny)}{nx} {capture}")
            
            while True:
                try:
                    choix_mouv = int(input("Choisir mouvement : ")) - 1
                    if 0 <= choix_mouv < len(mouvements):
                        nx, ny = mouvements[choix_mouv]
                        break
                except:
                    pass
                print("Choix invalide!")
            
            # Vérifier si c'est une capture
            if jeu[nx][ny] != '.':
                deplacements_sans_prise = 0
            else:
                deplacements_sans_prise += 1
            
            jeu = jouerMouvement(jeu, x, y, nx, ny)
            print(f"Vous déplacez {piece_type} de {chr(ord('A') + y)}{x} vers {chr(ord('A') + ny)}{nx}")
            
        else:
            # Tour de la machine
            print("\nTour de la machine...")
            mouvement = meilleurMouvementMachine(jeu, regle)
            
            if mouvement:
                (x1, y1), (x2, y2) = mouvement
                piece = jeu[x1][y1].upper()
                
                # Vérifier si c'est une capture
                if jeu[x2][y2] != '.':
                    deplacements_sans_prise = 0
                    print(f"Machine capture avec {piece}")
                else:
                    deplacements_sans_prise += 1
                
                jeu = jouerMouvement(jeu, x1, y1, x2, y2)
                print(f"Machine déplace {piece} de {chr(ord('A') + y1)}{x1} vers {chr(ord('A') + y2)}{x2}")
            else:
                print("La machine ne peut pas jouer!")
                break
        
        affiche(jeu)
        tour = 'O' if tour == 'X' else 'X'

# Lancement du jeu
jouerPartie()