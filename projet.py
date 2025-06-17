import math
import copy

# --- Constantes ---
TAILLE = 4  # Plateau 4x4
types_pieces_par_regle = {
    1: ['Q', 'R', 'B', 'N'],
    2: ['R', 'B', 'N', 'Q'],  # Q = Pion ici
    3: ['R', 'B', 'N', 'Q'],  # Q = Roi ici
}
valeurs_variante = {
    1: {'Q': 9, 'R': 5, 'B': 3, 'N': 3},
    2: {'Q': 1, 'R': 5, 'B': 3, 'N': 3, 'P': 1}, # P: pion, pour clarifier
    3: {'Q': 100, 'R': 5, 'B': 3, 'N': 3, 'K': 100}, # K: roi, pour clarifier
}

def nouveau_plateau():
    """Crée un nouveau plateau de jeu vide."""
    return [['.' for _ in range(TAILLE)] for _ in range(TAILLE)]

def afficher_plateau(p):
    """Affiche le plateau de jeu de manière lisible."""
    print("  " + " ".join(chr(ord('a') + j) for j in range(TAILLE)))
    for i in range(TAILLE):
        print(f"{i+1} " + " ".join(p[i]))
    print()

def coups_possibles_placement(p):
    """Retourne une liste des positions vides où une pièce peut être placée."""
    return [(i, j) for i in range(TAILLE) for j in range(TAILLE) if p[i][j] == '.']

def jouer_placement(p, coup, piece):
    """Place une pièce sur le plateau et retourne le nouveau plateau."""
    i, j = coup
    new_p = copy.deepcopy(p)
    new_p[i][j] = piece
    return new_p

def coups_possibles(p, joueur, regle):
    """Génère tous les coups légaux pour un joueur donné selon la règle active."""
    coups = []
    # Détermine les pièces du joueur (majuscules pour 'O', minuscules pour 'X')
    pieces_joueur = "RBNQPK" if joueur == 'O' else "rbnqpk"
    for i in range(TAILLE):
        for j in range(TAILLE):
            if p[i][j] in pieces_joueur:
                # Ajoute les coups spécifiques à chaque type de pièce
                coups.extend(coups_piece(p, i, j, regle))
    return coups

def coups_piece(p, i, j, regle):
    """Génère les coups possibles pour une pièce donnée à la position (i, j)."""
    piece = p[i][j]
    joueur = 'O' if piece.isupper() else 'X'
    piece_type = piece.upper() # Type de pièce (Q, R, B, N)
    coups = []

    if regle == 1: # Règle classique
        if piece_type == 'Q': # Reine: toutes directions, longue portée
            coups.extend(directions(p, i, j, joueur, [(1,0),(0,1),(-1,0),(0,-1),(1,1),(-1,1),(1,-1),(-1,-1)]))
        elif piece_type == 'R': # Tour: lignes droites, longue portée
            coups.extend(directions(p, i, j, joueur, [(1,0),(0,1),(-1,0),(0,-1)]))
        elif piece_type == 'B': # Fou: diagonales, longue portée
            coups.extend(directions(p, i, j, joueur, [(1,1),(-1,1),(1,-1),(-1,-1)]))
        elif piece_type == 'N': # Cavalier: en L (mouvements fixes)
            for di,dj in [(-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1)]:
                ni, nj = i+di, j+dj
                if 0 <= ni < TAILLE and 0 <= nj < TAILLE:
                    cible = p[ni][nj]
                    # Peut se déplacer sur case vide ou capturer pièce adverse
                    if cible == '.' or (cible.islower() if joueur == 'O' else cible.isupper()):
                        coups.append(((i,j),(ni,nj)))
    elif regle == 2: # Règle Reine-Pion (Q se comporte comme un pion)
        if piece_type == 'Q': # Q (Pion): avance/recule d'une case, prend en diagonale
            # Mouvement avant ou arrière (1 case)
            for di in [-1, 1]: # Permet d'avancer ou reculer d'une case (vers le haut ou vers le bas)
                ni = i + di
                if 0 <= ni < TAILLE and p[ni][j] == '.': # Si la case est vide
                    coups.append(((i, j), (ni, j)))
            # Prise en diagonale (avant et arrière)
            for di in [-1, 1]:
                for dj in [-1, 1]:
                    ni, nj = i + di, j + dj
                    if 0 <= ni < TAILLE and 0 <= nj < TAILLE:
                        cible = p[ni][nj]
                        # Peut prendre seulement une pièce adverse en diagonale
                        if cible != '.' and (cible.islower() if joueur == 'O' else cible.isupper()):
                            coups.append(((i,j),(ni,nj)))
        elif piece_type == 'R': # Tour: lignes droites, longue portée
            coups.extend(directions(p, i, j, joueur, [(1,0),(0,1),(-1,0),(0,-1)]))
        elif piece_type == 'B': # Fou: diagonales, longue portée
            coups.extend(directions(p, i, j, joueur, [(1,1),(-1,1),(1,-1),(-1,-1)]))
        elif piece_type == 'N': # Cavalier: en L
            for di,dj in [(-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1)]:
                ni, nj = i+di, j+dj
                if 0 <= ni < TAILLE and 0 <= nj < TAILLE:
                    cible = p[ni][nj]
                    if cible == '.' or (cible.islower() if joueur == 'O' else cible.isupper()):
                        coups.append(((i,j),(ni,nj)))
    elif regle == 3: # Règle Reine-Roi (Q se comporte comme un roi)
        if piece_type == 'Q': # Q (Roi): une case dans toutes les directions
            for di in [-1, 0, 1]:
                for dj in [-1, 0, 1]:
                    if di == 0 and dj == 0: # Ne peut pas rester sur place
                        continue
                    ni, nj = i+di, j+dj
                    if 0 <= ni < TAILLE and 0 <= nj < TAILLE:
                        cible = p[ni][nj]
                        if cible == '.' or (cible.islower() if joueur == 'O' else cible.isupper()):
                            coups.append(((i,j),(ni,nj)))
        elif piece_type == 'R': # Tour: lignes droites, longue portée
            coups.extend(directions(p, i, j, joueur, [(1,0),(0,1),(-1,0),(0,-1)]))
        elif piece_type == 'B': # Fou: diagonales, longue portée
            coups.extend(directions(p, i, j, joueur, [(1,1),(-1,1),(1,-1),(-1,-1)]))
        elif piece_type == 'N': # Cavalier: en L
            for di,dj in [(-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1)]:
                ni, nj = i+di, j+dj
                if 0 <= ni < TAILLE and 0 <= nj < TAILLE:
                    cible = p[ni][nj]
                    if cible == '.' or (cible.islower() if joueur == 'O' else cible.isupper()):
                        coups.append(((i,j),(ni,nj)))
    return coups

def directions(p, i, j, joueur, dirs):
    """Calcule les coups pour les pièces à longue portée (Tour, Fou, Reine)."""
    coups = []
    for di, dj in dirs:
        for k in range(1, TAILLE): # Parcourt les cases dans une direction jusqu'au bord
            ni, nj = i + di*k, j + dj*k
            if not (0 <= ni < TAILLE and 0 <= nj < TAILLE): # Hors du plateau
                break
            cible = p[ni][nj]
            if cible == '.': # Case vide, peut y aller
                coups.append(((i,j),(ni,nj)))
            elif (cible.islower() if joueur == 'O' else cible.isupper()): # Pièce adverse, peut capturer
                coups.append(((i,j),(ni,nj)))
                break # S'arrête après la capture
            else: # Pièce amie, ne peut pas aller plus loin
                break
    return coups

def jouer_mouvement(p, coup):
    """Effectue un mouvement sur le plateau et retourne le nouveau plateau et si une prise a eu lieu."""
    (i1, j1), (i2, j2) = coup # Coordonnées de départ et d'arrivée
    new_p = copy.deepcopy(p)
    prise = new_p[i2][j2] != '.' # Vérifie s'il y a une pièce sur la case d'arrivée (prise)
    new_p[i2][j2] = new_p[i1][j1] # Déplace la pièce
    new_p[i1][j1] = '.' # Vide la case de départ
    return new_p, prise

def position_roi(p, joueur, regle):
    """Retourne la position du 'Roi' (la Reine 'Q') pour la règle 3."""
    if regle == 3:
        c = 'Q' if joueur == 'O' else 'q'
        for i in range(TAILLE):
            for j in range(TAILLE):
                if p[i][j] == c:
                    return (i, j)
    return None # Pas de roi ou règle non applicable

def menace_roi(p, joueur, regle):
    """Vérifie si le 'Roi' d'un joueur est menacé dans la règle 3."""
    roi = position_roi(p, joueur, regle)
    if not roi and regle == 3: # Si le roi n'existe plus pour la règle 3, il est "menacé" (capturé)
        return True
    elif not roi: # Pas de roi pour les autres règles, donc pas de menace de roi
        return False

    adv = inverse(joueur) # Joueur adverse
    if regle == 3:
        adv_coups = coups_possibles(p, adv, regle) # Coups possibles de l'adversaire
        for coup in adv_coups:
            if coup[1] == roi: # Si un coup adverse peut atteindre la position du roi
                return True
    return False

def echec_et_mat(p, joueur, regle):
    """Vérifie si le joueur est en échec et mat dans la règle 3."""
    if regle != 3:
        return False

    if not menace_roi(p, joueur, regle): # Doit être en échec pour être en échec et mat
        return False
    
    coups_legaux = coups_possibles(p, joueur, regle)
    for coup in coups_legaux:
        np, _ = jouer_mouvement(p, coup)
        if not menace_roi(np, joueur, regle): # Si un coup permet de sortir de l'échec
            return False
    return True # Aucun coup ne permet de sortir de l'échec

def pat(p, joueur, regle):
    """Vérifie si le joueur est en pat dans la règle 3."""
    if regle != 3:
        return False

    if menace_roi(p, joueur, regle): # Ne peut pas être en pat si en échec
        return False

    coups_legaux = coups_possibles(p, joueur, regle)
    # Si aucun coup légal n'est possible et pas en échec, c'est un pat
    return not coups_legaux

def victoire(p, joueur, regle, nb_sans_prise):
    """Vérifie les conditions de victoire ou de match nul."""
    pieces_adv = 'rbnqpk' if joueur == 'O' else 'RBNQPK'

    if regle == 1 or regle == 2:
        # Condition 1: Capture de toutes les pièces adverses
        reste_pieces_adv = [cell for row in p for cell in row if cell in pieces_adv]
        if not reste_pieces_adv: # Si l'adversaire n'a plus de pièces
            return True, joueur # Le joueur actuel gagne
        
        # Condition 2: 5 déplacements sans prise
        if nb_sans_prise >= 5:
            vO = score_total(p, 'O', regle)
            vX = score_total(p, 'X', regle)
            if vO > vX:
                return True, 'O'
            elif vX > vO:
                return True, 'X'
            else:
                return True, 'N' # Match nul
    elif regle == 3:
        adv = inverse(joueur)
        # Condition 1: Roi adverse capturé
        if not position_roi(p, adv, regle):
            return True, joueur # Le joueur actuel gagne
        
        # Condition 2: Échec et mat de l'adversaire
        if echec_et_mat(p, adv, regle):
            return True, joueur # Le joueur actuel gagne
        
        # Condition 3: Pat de l'adversaire
        if pat(p, adv, regle):
            return True, 'N' # Match nul
        
        # Condition 4: 5 déplacements sans prise
        if nb_sans_prise >= 5:
            vO = score_total(p, 'O', regle)
            vX = score_total(p, 'X', regle)
            if vO > vX:
                return True, 'O'
            elif vX > vO:
                return True, 'X'
            else:
                return True, 'N' # Match nul
    
    # Vérification des coups légaux pour le joueur actuel
    # Si le joueur actuel n'a plus de coups possibles et n'est pas en échec (règle 3), c'est un pat pour lui-même
    if not coups_possibles(p, joueur, regle):
        if regle == 3 and not menace_roi(p, joueur, regle):
            return True, 'N' # Pat pour le joueur actuel
        elif regle == 3 and menace_roi(p, joueur, regle):
            return True, adv # Échec et mat pour le joueur actuel
        elif regle != 3: # Pas de coups possibles dans les règles 1 ou 2
            return True, 'N' # Bloqué, considéré comme nul si pas de capture totale

    return False, None # La partie continue

def score_total(p, joueur, regle):
    """Calcule le score total des pièces d'un joueur sur le plateau."""
    valeurs = valeurs_variante[regle]
    pieces = "RBNQPK" if joueur == 'O' else "rbnqpk"
    total = 0
    for row in p:
        for cell in row:
            if cell in pieces:
                total += valeurs.get(cell.upper(), 0) # Utilise la valeur de la pièce (en majuscule)
    return total

def eval_heuristique(p, regle):
    """Évalue la valeur d'un plateau pour l'IA (joueur 'O')."""
    valeurs = valeurs_variante[regle]
    score = 0
    
    # Mobilité: bonus pour le joueur qui a plus de coups possibles
    mobilite_O = len(coups_possibles(p, 'O', regle))
    mobilite_X = len(coups_possibles(p, 'X', regle))
    
    for i, row in enumerate(p):
        for j, cell in enumerate(row):
            if cell == '.':
                continue
            
            joueur_piece = 'O' if cell.isupper() else 'X'
            adv_piece = 'X' if joueur_piece == 'O' else 'O'
            val = valeurs.get(cell.upper(), 0) # Valeur de base de la pièce
            bonus_piece = 0

            # Bonus de centralisation pour le 'Roi' (Q) dans la règle 3
            if regle == 3 and cell.upper() == 'Q':
                if 1 <= i <= 2 and 1 <= j <= 2: # Cases centrales
                    bonus_piece += 10

            # Bonus si la pièce est protégée (une pièce alliée peut attaquer sa position)
            is_protegee = False
            for r_ami in range(TAILLE):
                for c_ami in range(TAILLE):
                    piece_ami = p[r_ami][c_ami]
                    if piece_ami != '.' and ((piece_ami.isupper() and joueur_piece == 'O') or \
                                             (piece_ami.islower() and joueur_piece == 'X')):
                        # Vérifie si une pièce alliée peut se déplacer vers la case (i,j) (ce qui la protège)
                        for coup_ami in coups_piece(p, r_ami, c_ami, regle):
                            if coup_ami[1] == (i, j):
                                is_protegee = True
                                break
                    if is_protegee:
                        break
                if is_protegee:
                    break
            if is_protegee:
                bonus_piece += 2

            # Malus si la pièce est attaquée (une pièce adverse peut attaquer sa position)
            is_attaquee = False
            for r_ennemi in range(TAILLE):
                for c_ennemi in range(TAILLE):
                    piece_ennemi = p[r_ennemi][c_ennemi]
                    if piece_ennemi != '.' and ((piece_ennemi.islower() and joueur_piece == 'O') or \
                                                (piece_ennemi.isupper() and joueur_piece == 'X')):
                        # Vérifie si une pièce adverse peut se déplacer vers la case (i,j) (ce qui l'attaque)
                        for coup_ennemi in coups_piece(p, r_ennemi, c_ennemi, regle):
                            if coup_ennemi[1] == (i, j):
                                is_attaquee = True
                                break
                    if is_attaquee:
                        break
                if is_attaquee:
                    break
            if is_attaquee:
                bonus_piece -= 3

            # Ajoute la valeur de la pièce et ses bonus/malus au score
            if joueur_piece == 'O':
                score += val + bonus_piece
            else: # joueur_piece == 'X'
                score -= val + bonus_piece

    # Pondère la mobilité dans l'évaluation heuristique
    score += 0.3 * (mobilite_O - mobilite_X)
    return score

def inverse(j):
    """Inverse le joueur (O <-> X)."""
    return 'X' if j == 'O' else 'O'

def val_max(p, alpha, beta, prof, joueur, regle, nb_sans_prise):
    """Implémentation de l'algorithme Minimax avec élagage Alpha-Beta pour le joueur maximisant (IA)."""
    fini, gagnant = victoire(p, joueur, regle, nb_sans_prise)
    if prof == 0 or fini:
        return eval_heuristique(p, regle), None # Retourne le score et aucun coup à la fin de la profondeur
    
    score_max = -math.inf
    meilleur_coup = None
    
    coups_legaux = coups_possibles(p, joueur, regle)
    if not coups_legaux: # Si aucun coup possible, retourne l'évaluation actuelle
        return eval_heuristique(p, regle), None

    for coup in coups_legaux:
        nouveau_plateau_apres_mouvement, prise = jouer_mouvement(p, coup)
        nsans = 0 if prise else nb_sans_prise + 1 # Réinitialise le compteur si prise

        score, _ = val_min(nouveau_plateau_apres_mouvement, alpha, beta, prof - 1, inverse(joueur), regle, nsans)
        
        if score > score_max:
            score_max = score
            meilleur_coup = coup
        
        alpha = max(alpha, score_max)
        if alpha >= beta: # Élément Alpha-Beta
            break
    return score_max, meilleur_coup

def val_min(p, alpha, beta, prof, joueur, regle, nb_sans_prise):
    """Implémentation de l'algorithme Minimax avec élagage Alpha-Beta pour le joueur minimisant (adversaire)."""
    fini, gagnant = victoire(p, joueur, regle, nb_sans_prise)
    if prof == 0 or fini:
        return eval_heuristique(p, regle), None
    
    score_min = math.inf
    meilleur_coup = None

    coups_legaux = coups_possibles(p, joueur, regle)
    if not coups_legaux: # Si aucun coup possible, retourne l'évaluation actuelle
        return eval_heuristique(p, regle), None

    for coup in coups_legaux:
        nouveau_plateau_apres_mouvement, prise = jouer_mouvement(p, coup)
        nsans = 0 if prise else nb_sans_prise + 1

        score, _ = val_max(nouveau_plateau_apres_mouvement, alpha, beta, prof - 1, inverse(joueur), regle, nsans)
        
        if score < score_min:
            score_min = score
            meilleur_coup = coup
        
        beta = min(beta, score_min)
        if beta <= alpha: # Élément Alpha-Beta
            break
    return score_min, meilleur_coup

# --- Fonction principale du jeu ---
def jouer_partie():
    """Gère le déroulement d'une partie de Chessquito."""
    print("Bienvenue à CHESSQUITO !")
    print("Choisissez la composition des pièces pour cette partie :")
    print("1 = REINE - TOUR - FOU - CAVALIER")
    print("2 = TOUR - FOU - CAVALIER - PION (la pièce 'Q' se comporte comme un pion)")
    print("3 = TOUR - FOU - CAVALIER - ROI (la pièce 'Q' se comporte comme un roi)")
    
    while True:
        try:
            regle = int(input("Votre choix (1/2/3) : "))
            if regle in [1, 2, 3]:
                break
            else:
                print("Choix invalide. Veuillez entrer 1, 2 ou 3.")
        except ValueError:
            print("Entrée invalide. Veuillez entrer un nombre.")
    
    pieces_disponibles = types_pieces_par_regle[regle]
    plateau = nouveau_plateau()

    premier_joueur = input("Qui commence la partie ? (X pour humain, O pour IA) : ").strip().upper()
    while premier_joueur not in ['X', 'O']:
        premier_joueur = input("Veuillez choisir 'X' ou 'O' : ").strip().upper()

    print("\n--- Phase 1 : Placement des pièces ---")
    # Chaque type de pièce est placé deux fois (une pour chaque joueur)
    for idx in range(len(pieces_disponibles)):
        # Détermine l'ordre des joueurs pour le placement (celui qui a commencé joue en premier son type de pièce)
        ordre_placement = [premier_joueur, inverse(premier_joueur)] 
        
        for joueur_actuel in ordre_placement:
            piece_symbole = pieces_disponibles[idx]
            
            # Détermine le nom de la pièce pour l'affichage (ex: 'Pion' si Q agit comme Pion)
            if regle == 2 and piece_symbole == 'Q':
                nom_piece_affichage = 'Pion'
            elif regle == 3 and piece_symbole == 'Q':
                nom_piece_affichage = 'Roi'
            else:
                nom_piece_affichage = piece_symbole
            
            # Détermine la pièce réelle à placer sur le plateau (minuscule pour humain, majuscule pour IA)
            vraie_piece_a_placer = piece_symbole.lower() if joueur_actuel == 'X' else piece_symbole
            
            print(f"\nJoueur {joueur_actuel} ( {'Humain' if joueur_actuel == 'X' else 'IA'} ) place un(e) {nom_piece_affichage} (symbole sur le plateau : '{vraie_piece_a_placer}')")
            afficher_plateau(plateau)
            
            if joueur_actuel == 'X': # Tour de l'Humain pour le placement
                coups_placement = coups_possibles_placement(plateau)
                if not coups_placement:
                    print("Aucun emplacement disponible pour placer la pièce. La partie est bloquée.")
                    return
                print("Emplacements disponibles :")
                for i, c in enumerate(coups_placement):
                    print(f"{i}: {chr(97 + c[1])}{c[0]+1}") # Affiche les positions en format échecs (ex: a1)
                
                choix_valide = False
                while not choix_valide:
                    try:
                        choix = int(input("Entrez le numéro de votre choix : "))
                        if 0 <= choix < len(coups_placement):
                            plateau = jouer_placement(plateau, coups_placement[choix], vraie_piece_a_placer)
                            choix_valide = True
                        else:
                            print("Choix invalide. Veuillez entrer un numéro de la liste.")
                    except ValueError:
                        print("Entrée invalide. Veuillez entrer un nombre.")
            else: # Tour de l'IA pour le placement
                meilleur_score = -math.inf
                meilleur_coup = None
                coups_disp_ia = coups_possibles_placement(plateau)
                if not coups_disp_ia:
                    print("L'IA ne peut pas placer sa pièce. La partie est bloquée.")
                    return
                # L'IA choisit le placement qui maximise son score heuristique initial
                for coup in coups_disp_ia:
                    temp_plateau = jouer_placement(plateau, coup, vraie_piece_a_placer)
                    score = eval_heuristique(temp_plateau, regle)
                    if score > meilleur_score:
                        meilleur_score = score
                        meilleur_coup = coup
                plateau = jouer_placement(plateau, meilleur_coup, vraie_piece_a_placer)
                print(f"L'IA a placé un(e) {nom_piece_affichage} en {chr(97 + meilleur_coup[1])}{meilleur_coup[0]+1}")

    print("\n--- Phase 2 : Mouvement des pièces ---")
    joueur_courant = premier_joueur
    nb_sans_prise = 0 # Compteur de tours sans prise pour la condition de match nul/victoire au score

    while True:
        afficher_plateau(plateau)
        
        # Vérifie les conditions de fin de partie avant le tour du joueur
        fini, gagnant = victoire(plateau, joueur_courant, regle, nb_sans_prise)
        
        if fini:
            if gagnant == 'N':
                print("\n--- Match nul ! ---")
            else:
                print(f"\n--- Le joueur {gagnant} a gagné ! ---")
            break

        print(f"Au tour du joueur {joueur_courant} ({'Humain' if joueur_courant == 'X' else 'IA'})")
        
        if joueur_courant == 'X': # Tour de l'Humain
            coups_legaux = coups_possibles(plateau, joueur_courant, regle)
            if not coups_legaux:
                # Si l'humain n'a pas de coups légaux, cela peut être un pat ou échec et mat
                print("Vous n'avez aucun coup possible.")
                if regle == 3 and menace_roi(plateau, joueur_courant, regle):
                    print(f"C'est un Échec et Mat ! Le joueur {inverse(joueur_courant)} (IA) gagne.")
                    gagnant = inverse(joueur_courant)
                elif regle == 3: # Pas en échec, mais aucun coup légal = pat
                    print("C'est un Pat ! Match nul.")
                    gagnant = 'N'
                else: # Autres règles, juste aucun coup légal
                    print("Aucun coup légal possible. La partie est bloquée. Match nul.")
                    gagnant = 'N'
                break

            print("Vos coups possibles :")
            for i, c in enumerate(coups_legaux):
                depart, arrivee = c
                print(f"{i}: {chr(ord('a')+depart[1])}{depart[0]+1} -> {chr(ord('a')+arrivee[1])}{arrivee[0]+1}")
            
            choix_valide = False
            coup_choisi = None
            while not choix_valide:
                try:
                    choix = int(input("Entrez le numéro de votre coup choisi : "))
                    if 0 <= choix < len(coups_legaux):
                        coup_choisi = coups_legaux[choix]
                        choix_valide = True
                    else:
                        print("Choix invalide. Veuillez entrer un numéro de la liste.")
                except ValueError:
                    print("Entrée invalide. Veuillez entrer un nombre.")
            
            plateau, prise = jouer_mouvement(plateau, coup_choisi)
            print(f"Vous avez joué : {chr(ord('a')+coup_choisi[0][1])}{coup_choisi[0][0]+1} -> {chr(ord('a')+coup_choisi[1][1])}{coup_choisi[1][0]+1}")
        else: # Tour de l'IA
            # L'IA utilise l'algorithme minimax pour choisir le meilleur coup
            _, coup_ia = val_max(plateau, -math.inf, math.inf, 2, 'O', regle, nb_sans_prise) # Profondeur 2 pour l'IA
            
            if coup_ia is not None:
                plateau, prise = jouer_mouvement(plateau, coup_ia)
                print(f"L'IA a joué : {chr(ord('a')+coup_ia[0][1])}{coup_ia[0][0]+1} -> {chr(ord('a')+coup_ia[1][1])}{coup_ia[1][0]+1}")
            else:
                # Si l'IA n'a pas de coups possibles, c'est un pat ou échec et mat
                print("L'IA n'a aucun coup possible.")
                if regle == 3 and menace_roi(plateau, joueur_courant, regle):
                    print(f"Échec et Mat ! Le joueur {inverse(joueur_courant)} (Humain) gagne.")
                    gagnant = inverse(joueur_courant)
                elif regle == 3: # Pas en échec, mais aucun coup légal = pat
                    print("Pat ! Match nul.")
                    gagnant = 'N'
                else: # Autres règles, juste aucun coup légal
                    print("Aucun coup légal possible pour l'IA. La partie est bloquée. Match nul.")
                    gagnant = 'N'
                break
        
        # Met à jour le compteur de tours sans prise
        nb_sans_prise = 0 if prise else nb_sans_prise + 1
        joueur_courant = inverse(joueur_courant) # Passe au joueur suivant

    # Affichage des résultats finaux une fois la partie terminée
    print("\n--- Résultat Final ---")
    if gagnant == 'N' or gagnant is None:
        # Si la partie s'est terminée sans gagnant clair (ex: par blocage ou score égal)
        vO = score_total(plateau, 'O', regle)
        vX = score_total(plateau, 'X', regle)
        print("Scores finaux :")
        print(f"IA (O) : {vO} | Humain (X) : {vX}")
        if vO > vX:
            gagnant = 'O'
        elif vX > vO:
            gagnant = 'X'
        else:
            print("Score égal. Match nul !")
            print("O = IA, X = Humain")
            return
    
    print(f"Le joueur {gagnant} a gagné !")
    print("O = IA, X = Humain, N = Nul")
    
    # Rappel de la règle jouée
    if regle == 1:
        print("Règle jouée : REINE - TOUR - FOU - CAVALIER")
    elif regle == 2:
        print("Règle jouée : TOUR - FOU - CAVALIER - PION (la pièce 'Q' se comporte comme un pion)")
    elif regle == 3:
        print("Règle jouée : TOUR - FOU - CAVALIER - ROI (la pièce 'Q' se comporte comme un roi)")
    
    print("Score final IA : ", score_total(plateau, 'O', regle), " | Score final Joueur : ", score_total(plateau, 'X', regle))

if __name__ == "__main__":
    jouer_partie()