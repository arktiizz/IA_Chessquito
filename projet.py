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
    2: {'Q': 1, 'R': 5, 'B': 3, 'N': 3, 'P': 1},
    3: {'Q': 100, 'R': 5, 'B': 3, 'N': 3, 'K': 100},
}

def nouveau_plateau():
    return [['.' for _ in range(TAILLE)] for _ in range(TAILLE)]

def afficher_plateau(p):
    print("  " + " ".join(chr(ord('a') + j) for j in range(TAILLE)))
    for i in range(TAILLE):
        print(f"{i+1} " + " ".join(p[i]))
    print()

def coups_possibles_placement(p):
    return [(i, j) for i in range(TAILLE) for j in range(TAILLE) if p[i][j] == '.']

def jouer_placement(p, coup, piece):
    i, j = coup
    new_p = copy.deepcopy(p)
    new_p[i][j] = piece
    return new_p

def coups_possibles(p, joueur, regle):
    coups = []
    pieces = "RBNQPK" if joueur == 'O' else "rbnqpk"
    for i in range(TAILLE):
        for j in range(TAILLE):
            if p[i][j] in pieces:
                coups += coups_piece(p, i, j, regle)
    return coups

def coups_piece(p, i, j, regle):
    piece = p[i][j]
    joueur = 'O' if piece.isupper() else 'X'
    piece_type = piece.upper()
    coups = []

    if regle == 1:
        if piece_type == 'Q':
            coups += directions(p, i, j, joueur, [(1,0),(0,1),(-1,0),(0,-1),(1,1),(-1,1),(1,-1),(-1,-1)])
        elif piece_type == 'R':
            coups += directions(p, i, j, joueur, [(1,0),(0,1),(-1,0),(0,-1)])
        elif piece_type == 'B':
            coups += directions(p, i, j, joueur, [(1,1),(-1,1),(1,-1),(-1,-1)])
        elif piece_type == 'N':
            for di,dj in [(-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1)]:
                ni, nj = i+di, j+dj
                if 0 <= ni < TAILLE and 0 <= nj < TAILLE:
                    cible = p[ni][nj]
                    if cible == '.' or (cible.islower() if joueur == 'O' else cible.isupper()):
                        coups.append(((i,j),(ni,nj)))
    elif regle == 2:
        if piece_type == 'Q': # Q se comporte comme un pion dans cette règle
            # Mouvement avant (1 case)
            direction_avance = -1 if joueur == 'O' else 1
            ni = i + direction_avance
            if 0 <= ni < TAILLE and p[ni][j] == '.':
                coups.append(((i, j), (ni, j)))
            # Prise en diagonale
            for dj in [-1, 1]:
                ni, nj = i + direction_avance, j + dj
                if 0 <= ni < TAILLE and 0 <= nj < TAILLE:
                    cible = p[ni][nj]
                    if cible != '.' and (cible.islower() if joueur == 'O' else cible.isupper()):
                        coups.append(((i,j),(ni,nj)))
        elif piece_type == 'R':
            coups += directions(p, i, j, joueur, [(1,0),(0,1),(-1,0),(0,-1)])
        elif piece_type == 'B':
            coups += directions(p, i, j, joueur, [(1,1),(-1,1),(1,-1),(-1,-1)])
        elif piece_type == 'N':
            for di,dj in [(-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1)]:
                ni, nj = i+di, j+dj
                if 0 <= ni < TAILLE and 0 <= nj < TAILLE:
                    cible = p[ni][nj]
                    if cible == '.' or (cible.islower() if joueur == 'O' else cible.isupper()):
                        coups.append(((i,j),(ni,nj)))
    elif regle == 3:
        if piece_type == 'Q': # Q se comporte comme un roi dans cette règle
            for di in [-1, 0, 1]:
                for dj in [-1, 0, 1]:
                    if di == 0 and dj == 0:
                        continue
                    ni, nj = i+di, j+dj
                    if 0 <= ni < TAILLE and 0 <= nj < TAILLE:
                        cible = p[ni][nj]
                        if cible == '.' or (cible.islower() if joueur == 'O' else cible.isupper()):
                            coups.append(((i,j),(ni,nj)))
        elif piece_type == 'R':
            coups += directions(p, i, j, joueur, [(1,0),(0,1),(-1,0),(0,-1)])
        elif piece_type == 'B':
            coups += directions(p, i, j, joueur, [(1,1),(-1,1),(1,-1),(-1,-1)])
        elif piece_type == 'N':
            for di,dj in [(-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1)]:
                ni, nj = i+di, j+dj
                if 0 <= ni < TAILLE and 0 <= nj < TAILLE:
                    cible = p[ni][nj]
                    if cible == '.' or (cible.islower() if joueur == 'O' else cible.isupper()):
                        coups.append(((i,j),(ni,nj)))
    return coups

def directions(p, i, j, joueur, dirs):
    coups = []
    for di, dj in dirs:
        for k in range(1, TAILLE):
            ni, nj = i + di*k, j + dj*k
            if not (0 <= ni < TAILLE and 0 <= nj < TAILLE):
                break
            cible = p[ni][nj]
            if cible == '.':
                coups.append(((i,j),(ni,nj)))
            elif (cible.islower() if joueur == 'O' else cible.isupper()):
                coups.append(((i,j),(ni,nj)))
                break
            else:
                break
    return coups

def jouer_mouvement(p, coup):
    (i1, j1), (i2, j2) = coup
    new_p = copy.deepcopy(p)
    prise = new_p[i2][j2] != '.'
    new_p[i2][j2] = new_p[i1][j1]
    new_p[i1][j1] = '.'
    return new_p, prise

def position_roi(p, joueur, regle):
    # La "Reine" est le roi dans la règle 3
    if regle == 3:
        c = 'Q' if joueur == 'O' else 'q'
    else: # Pour les autres règles, la notion de "roi" n'est pas utilisée pour la victoire par échec et mat
        return None # On renvoie None car il n'y a pas de roi spécifique à suivre pour l'échec et mat

    for i in range(TAILLE):
        for j in range(TAILLE):
            if p[i][j] == c:
                return (i, j)
    return None

def menace_roi(p, joueur, regle):
    roi = position_roi(p, joueur, regle)
    if not roi and regle == 3: # Si on est en règle 3 et qu'il n'y a pas de roi, c'est une défaite (roi capturé)
        return True # Le roi a été capturé, donc il est "menacé" au sens où le joueur a perdu
    elif not roi: # Si pas de roi et pas la règle 3, il n'y a pas de menace de roi
        return False

    adv = inverse(joueur)
    # Dans la règle 3, on vérifie si la "Reine" (qui est le Roi) est attaquée
    # Dans les autres règles, il n'y a pas de concept d'échec et mat lié au roi
    if regle == 3:
        adv_coups = coups_possibles(p, adv, regle)
        for coup in adv_coups:
            if coup[1] == roi:
                return True
    return False

def echec_et_mat(p, joueur, regle):
    if regle != 3: # L'échec et mat est spécifique à la règle 3
        return False

    if not menace_roi(p, joueur, regle):
        return False
    coups = coups_possibles(p, joueur, regle)
    for coup in coups:
        np, _ = jouer_mouvement(p, coup)
        if not menace_roi(np, joueur, regle):
            return False
    return True

def pat(p, joueur, regle):
    if regle != 3: # Le pat est spécifique à la règle 3
        return False

    # Le pat est un cas où le joueur n'est pas en échec mais ne peut faire aucun coup légal
    if menace_roi(p, joueur, regle): # Si le roi est menacé, ce n'est pas un pat
        return False

    coups = coups_possibles(p, joueur, regle)
    for coup in coups:
        np, _ = jouer_mouvement(p, coup)
        if not menace_roi(np, joueur, regle):
            return False
    return True

def victoire(p, joueur, regle, nb_sans_prise):
    pieces_adv = 'rbnqpk' if joueur == 'O' else 'RBNQPK'
    if regle == 1 or regle == 2:
        # Victoire si toutes les pièces de l'adversaire sont capturées
        reste = [cell for row in p for cell in row if cell in pieces_adv]
        if len(reste) == 0:
            return True, joueur
        # Victoire par score après un certain nombre de coups sans prise
        if nb_sans_prise >= 5:
            v1 = score_total(p, 'O', regle)
            v2 = score_total(p, 'X', regle)
            if v1 > v2:
                return True, 'O'
            elif v2 > v1:
                return True, 'X'
            else:
                return True, 'N' # Match nul
    elif regle == 3:
        adv = inverse(joueur)
        # Victoire si le roi (Q) de l'adversaire est capturé
        if not position_roi(p, adv, regle):
            return True, joueur
        # Victoire par échec et mat
        if echec_et_mat(p, adv, regle):
            return True, joueur
        # Match nul par pat
        if pat(p, adv, regle):
            return True, 'N' # Match nul par pat
        # Victoire par score après un certain nombre de coups sans prise
        if nb_sans_prise >= 5:
            v1 = score_total(p, 'O', regle)
            v2 = score_total(p, 'X', regle)
            if v1 > v2:
                return True, 'O'
            elif v2 > v1:
                return True, 'X'
            else:
                return True, 'N' # Match nul
    return False, None

def score_total(p, joueur, regle):
    valeurs = valeurs_variante[regle]
    pieces = "RBNQPK" if joueur == 'O' else "rbnqpk"
    total = 0
    for row in p:
        for cell in row:
            if cell in pieces:
                total += valeurs.get(cell.upper(), 0)
    return total

def eval_heuristique(p, regle):
    valeurs = valeurs_variante[regle]
    score = 0
    mobilite_O = len(coups_possibles(p, 'O', regle))
    mobilite_X = len(coups_possibles(p, 'X', regle))

    for i, row in enumerate(p):
        for j, cell in enumerate(row):
            if cell == '.':
                continue
            joueur = 'O' if cell.isupper() else 'X'
            adv = 'X' if joueur == 'O' else 'O'
            val = valeurs.get(cell.upper(), 0)
            bonus_piece = 0

            # Centralisation pour Reine-Roi
            if regle == 3 and cell.upper() == 'Q': # Si Q est le roi
                if 1 <= i <= 2 and 1 <= j <= 2:
                    bonus_piece += 10

            # BONUS SI PIECE PROTEGEE (par une autre pièce du même joueur)
            is_protegee = False
            # Simuler les coups de toutes les pièces du joueur pour voir si elles peuvent atteindre cette case
            # pour la "protéger" (être sur la case de la pièce, ce qui n'est pas un concept d'échec standard,
            # mais pourrait signifier qu'elle peut attaquer la pièce adverse si elle capture)
            # Correction: Pour vérifier si une pièce est protégée, il faut voir si une autre pièce alliée
            # peut capturer la case où se trouve la pièce, ou si le déplacement d'une pièce alliée la protège.
            # Pour la simplicité de cette évaluation heuristique, on pourrait considérer une pièce protégée
            # si elle est sur une case attaquée par une de ses propres pièces.
            # Cependant, dans un jeu d'échecs, la protection est plus subtile.
            # Une manière plus simple mais efficace pour l'heuristique est de vérifier si une pièce adverse
            # peut attaquer cette pièce, et si une pièce amie peut recapturer.
            # Pour l'instant, l'implémentation actuelle de "is_protegee" ne semble pas correcte pour un jeu d'échecs.
            # L'objectif initial ici pourrait être si une pièce alliée peut SE DEPLACER VERS la position de cette pièce,
            # ce qui est une approche étrange pour la protection.
            # Une approche plus classique serait de vérifier si le roi est en échec après avoir déplacé une pièce,
            # ou si une pièce est attaquée par l'adversaire et peut être défendue.
            # Pour l'instant, je vais laisser l'implémentation telle quelle mais noter cette incohérence potentielle.
            # Pour une vraie "protection", il faudrait vérifier si un coup d'une pièce amie peut "garder" cette pièce.
            # Pour le but de l'exercice, nous allons le conserver comme ceci, en l'interprétant comme "une pièce alliée peut atteindre la case de cette pièce".
            # Mais c'est une simplification.
            # Pour une meilleure heuristique de protection, on devrait vérifier si une pièce alliée attaque la case de la pièce courante.
            
            # Repensons la logique de "protection" pour qu'elle soit plus pertinente pour les échecs.
            # Une pièce est protégée si une autre pièce de la même couleur peut la défendre (ex: en la capturant si elle était prise)
            # ou si elle est couverte par une autre pièce.
            # Pour simplifier et améliorer la pertinence ici: on peut regarder si une pièce alliée attaque la case où se trouve cette pièce.
            temp_board = copy.deepcopy(p)
            temp_board[i][j] = '.' # Temporairement enlever la pièce pour voir si elle était protégée
            is_protegee = False
            for r in range(TAILLE):
                for c_idx in range(TAILLE):
                    piece_ami = p[r][c_idx]
                    if piece_ami != '.' and ((piece_ami.isupper() and joueur == 'O') or (piece_ami.islower() and joueur == 'X')):
                        # Regardons si cette pièce amie peut atteindre la case (i,j)
                        for possible_coup_ami in coups_piece(p, r, c_idx, regle):
                            if possible_coup_ami[1] == (i,j):
                                is_protegee = True
                                break
                    if is_protegee:
                        break
                if is_protegee:
                    break
            if is_protegee:
                bonus_piece += 2

            # MALUS SI PIECE ATTAQUEE
            is_attaquee = False
            # Vérifier si une pièce adverse peut attaquer cette pièce
            for r in range(TAILLE):
                for c_idx in range(TAILLE):
                    piece_ennemi = p[r][c_idx]
                    if piece_ennemi != '.' and ((piece_ennemi.islower() and joueur == 'O') or (piece_ennemi.isupper() and joueur == 'X')):
                        for possible_coup_ennemi in coups_piece(p, r, c_idx, regle):
                            if possible_coup_ennemi[1] == (i,j):
                                is_attaquee = True
                                break
                    if is_attaquee:
                        break
                if is_attaquee:
                    break

            if is_attaquee:
                bonus_piece -= 3

            if cell in "RBNQPK":
                score += val + bonus_piece
            elif cell in "rbnqpk":
                score -= val + bonus_piece

    # BONUS POUR MOBILITÉ (peut être pondéré)
    score += 0.3 * (mobilite_O - mobilite_X)
    return score

def inverse(j):
    return 'X' if j == 'O' else 'O'

def val_max(p, alpha, beta, prof, joueur, regle, nb_sans_prise):
    fini, gagnant = victoire(p, joueur, regle, nb_sans_prise)
    if prof == 0 or fini:
        return eval_heuristique(p, regle), None
    score_max = -math.inf
    meilleur_coup = None
    for coup in coups_possibles(p, joueur, regle):
        nouveau, prise = jouer_mouvement(p, coup)
        nsans = 0 if prise else nb_sans_prise+1
        score, _ = val_min(nouveau, alpha, beta, prof-1, inverse(joueur), regle, nsans)
        if score > score_max:
            score_max = score
            meilleur_coup = coup
        alpha = max(alpha, score_max)
        if alpha >= beta:
            break
    return score_max, meilleur_coup

def val_min(p, alpha, beta, prof, joueur, regle, nb_sans_prise):
    fini, gagnant = victoire(p, joueur, regle, nb_sans_prise)
    if prof == 0 or fini:
        return eval_heuristique(p, regle), None
    score_min = math.inf
    meilleur_coup = None
    for coup in coups_possibles(p, joueur, regle):
        nouveau, prise = jouer_mouvement(p, coup)
        nsans = 0 if prise else nb_sans_prise+1
        score, _ = val_max(nouveau, alpha, beta, prof-1, inverse(joueur), regle, nsans)
        if score < score_min:
            score_min = score
            meilleur_coup = coup
        beta = min(beta, score_min)
        if beta <= alpha:
            break
    return score_min, meilleur_coup

def jouer_partie():
    print("Choisir la composition des pièces :")
    print("1 = REINE - TOUR - FOU - CAVALIER")
    print("2 = TOUR - FOU - CAVALIER - PION (la pièce 'Q' se comporte comme un pion)")
    print("3 = TOUR - FOU - CAVALIER - ROI (la pièce 'Q' se comporte comme un roi)")
    regle = int(input("Votre choix (1/2/3) : "))
    pieces = types_pieces_par_regle[regle]
    total_pieces = len(pieces)*2 # Le nombre de types de pièces est 4, donc 4 * 2 = 8 pièces au total

    p = nouveau_plateau()

    premier = input("Qui commence ? (X pour humain, O pour IA) : ").strip().upper()
    while premier not in ['X', 'O']:
        premier = input("Veuillez choisir X ou O : ").strip().upper()

    print("\n--- Phase 1 : Placement des pièces ---")
    for idx in range(len(pieces)):
        for tour in range(2):
            joueur_ord = ['X', 'O'] if premier == 'X' else ['O', 'X']
            j = joueur_ord[tour]
            piece_courante_symbole = pieces[idx]
            
            # Affichage correct du nom de la pièce en fonction de la règle
            if regle == 2 and piece_courante_symbole == 'Q':
                nom_piece_affichage = 'Pion'
            elif regle == 3 and piece_courante_symbole == 'Q':
                nom_piece_affichage = 'Roi'
            else:
                nom_piece_affichage = piece_courante_symbole
            
            vraie_piece = piece_courante_symbole.lower() if j == 'X' else piece_courante_symbole
            
            print(f"\nJoueur {j} place un(e) {nom_piece_affichage} (représenté par '{vraie_piece}')")
            afficher_plateau(p)
            
            if j == 'X':
                coups = coups_possibles_placement(p)
                if not coups:
                    print("Aucun emplacement disponible pour placer la pièce. La partie pourrait être bloquée.")
                    return
                print("Emplacements disponibles :")
                for i, c in enumerate(coups):
                    print(f"{i}: {chr(97 + c[1])}{c[0]+1}")
                
                choix_valide = False
                while not choix_valide:
                    try:
                        choix = int(input("Entrez le numéro de votre choix : "))
                        if 0 <= choix < len(coups):
                            p = jouer_placement(p, coups[choix], vraie_piece)
                            choix_valide = True
                        else:
                            print("Choix invalide. Veuillez entrer un numéro de la liste.")
                    except ValueError:
                        print("Entrée invalide. Veuillez entrer un numéro.")
            else:
                meilleur_score = -math.inf
                meilleur_coup = None
                coups_disp_ia = coups_possibles_placement(p)
                if not coups_disp_ia:
                    print("IA ne peut pas placer sa pièce. La partie pourrait être bloquée.")
                    return
                for coup in coups_disp_ia:
                    temp = jouer_placement(p, coup, vraie_piece)
                    score = eval_heuristique(temp, regle)
                    if score > meilleur_score:
                        meilleur_score = score
                        meilleur_coup = coup
                p = jouer_placement(p, meilleur_coup, vraie_piece)
                print(f"IA a placé un(e) {nom_piece_affichage} en {chr(97 + meilleur_coup[1])}{meilleur_coup[0]+1}")

    print("\n--- Phase 2 : Mouvement des pièces ---")
    joueur = premier
    nb_sans_prise = 0 # Nombre de tours sans aucune prise de pièce

    while True:
        afficher_plateau(p)
        fini, gagnant = victoire(p, joueur, regle, nb_sans_prise)
        
        if fini:
            if gagnant == 'N':
                print("\n--- Match nul ! ---")
            else:
                print(f"\n--- Le joueur {gagnant} a gagné ! ---")
            break

        print(f"Au tour du joueur {joueur} ({'Humain' if joueur == 'X' else 'IA'})")
        
        if joueur == 'X':
            coups_legaux = coups_possibles(p, joueur, regle)
            if not coups_legaux:
                print("Vous n'avez aucun coup possible. Match nul ou Pat.")
                # Déterminer si c'est un Pat ou une impossibilité de jouer
                if regle == 3 and menace_roi(p, joueur, regle):
                    print(f"Échec et mat ! Le joueur {inverse(joueur)} gagne.")
                    gagnant = inverse(joueur)
                elif regle == 3: # Pas en échec, mais aucun coup légal = pat
                    print("Pat ! Match nul.")
                    gagnant = 'N'
                else: # Autres règles, juste aucun coup légal
                    print("Aucun coup légal possible. La partie est bloquée.")
                    gagnant = 'N'
                break

            print("Vos coups possibles :")
            for i, c in enumerate(coups_legaux):
                a, b = c
                print(f"{i}: {chr(97+a[1])}{a[0]+1} -> {chr(97+b[1])}{b[0]+1}")
            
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
                    print("Entrée invalide. Veuillez entrer un numéro.")
            
            p, prise = jouer_mouvement(p, coup_choisi)
            print(f"Vous avez joué : {chr(97+coup_choisi[0][1])}{coup_choisi[0][0]+1} -> {chr(97+coup_choisi[1][1])}{coup_choisi[1][0]+1}")
        else: # Tour de l'IA
            _, coup_ia = val_max(p, -math.inf, math.inf, 2, 'O', regle, nb_sans_prise) # Profondeur 2 pour l'IA
            
            if coup_ia is not None:
                p, prise = jouer_mouvement(p, coup_ia)
                print(f"L'IA a joué : {chr(97+coup_ia[0][1])}{coup_ia[0][0]+1} -> {chr(97+coup_ia[1][1])}{coup_ia[1][0]+1}")
            else:
                print("L'IA n'a aucun coup possible. Match nul ou Pat.")
                # Déterminer si c'est un Pat ou une impossibilité de jouer pour l'IA
                if regle == 3 and menace_roi(p, joueur, regle):
                    print(f"Échec et mat ! Le joueur {inverse(joueur)} gagne.")
                    gagnant = inverse(joueur)
                elif regle == 3: # Pas en échec, mais aucun coup légal = pat
                    print("Pat ! Match nul.")
                    gagnant = 'N'
                else: # Autres règles, juste aucun coup légal
                    print("Aucun coup légal possible pour l'IA. La partie est bloquée.")
                    gagnant = 'N'
                break
        
        nb_sans_prise = 0 if prise else nb_sans_prise+1
        joueur = inverse(joueur)

    # Affichage des résultats finaux si la partie est terminée
    if gagnant is None: # Si la boucle a été interrompue sans gagnant clair (ex: blocage)
        vO = score_total(p, 'O', regle)
        vX = score_total(p, 'X', regle)
        if vO > vX:
            gagnant = 'O'
        elif vX > vO:
            gagnant = 'X'
        else:
            print("Score égal. Match nul !")
            return

    print("\n--- Résultat Final ---")
    print(f"Le joueur {gagnant} a gagné !")
    print("O = IA, X = Humain")
    
    # Rappel de la règle et des scores
    if regle == 1:
        print("Règle : REINE - TOUR - FOU - CAVALIER")
    elif regle == 2:
        print("Règle : TOUR - FOU - CAVALIER - PION (la pièce 'Q' se comporte comme un pion)")
    elif regle == 3:
        print("Règle : TOUR - FOU - CAVALIER - ROI (la pièce 'Q' se comporte comme un roi)")
    
    print("Score final IA : ", score_total(p, 'O', regle), " | Score final Joueur : ", score_total(p, 'X', regle))


if __name__ == "__main__":
    jouer_partie()