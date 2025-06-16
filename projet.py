import math
import copy

# --- Constantes ---
TAILLE = 4  # Plateau 4x4
types_pieces_par_regle = {
    1: ['Q', 'R', 'B', 'N'],
    2: ['R', 'B', 'N', 'Q', 'P'],  # Q = Pion ici
    3: ['R', 'B', 'N', 'Q', 'K'],  # Q = Roi ici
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
        if piece_type == 'Q':
            for di in [-1, 1]:
                ni = i + di
                if 0 <= ni < TAILLE and p[ni][j] == '.':
                    coups.append(((i, j), (ni, j)))
            for di in [-1, 1]:
                for dj in [-1, 1]:
                    ni, nj = i+di, j+dj
                    if 0 <= ni < TAILLE and 0 <= nj < TAILLE:
                        cible = p[ni][nj]
                        if cible != '.' and (cible.islower() if joueur == 'O' else cible.isupper()):
                            coups.append(((i,j),(ni,nj)))
        elif piece_type == 'P':
            for di in [-1, 1]:
                ni = i + di
                if 0 <= ni < TAILLE and p[ni][j] == '.':
                    coups.append(((i, j), (ni, j)))
                for dj in [-1, 1]:
                    nj = j + dj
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
        if piece_type == 'Q' or piece_type == 'K':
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
    c = 'Q' if joueur == 'O' else 'q'
    for i in range(TAILLE):
        for j in range(TAILLE):
            if p[i][j] == c:
                return (i, j)
    return None

def menace_roi(p, joueur, regle):
    roi = position_roi(p, joueur, regle)
    if not roi:
        return False
    adv = inverse(joueur)
    adv_coups = coups_possibles(p, adv, regle)
    for coup in adv_coups:
        if coup[1] == roi:
            return True
    return False

def echec_et_mat(p, joueur, regle):
    if not menace_roi(p, joueur, regle):
        return False
    coups = coups_possibles(p, joueur, regle)
    for coup in coups:
        np, _ = jouer_mouvement(p, coup)
        if not menace_roi(np, joueur, regle):
            return False
    return True

def pat(p, joueur, regle):
    coups = coups_possibles(p, joueur, regle)
    for coup in coups:
        np, _ = jouer_mouvement(p, coup)
        if not menace_roi(np, joueur, regle):
            return False
    return True

def victoire(p, joueur, regle, nb_sans_prise):
    pieces_adv = 'rbnqpk' if joueur == 'O' else 'RBNQPK'
    if regle == 1 or regle == 2:
        reste = [cell for row in p for cell in row if cell in pieces_adv]
        if len(reste) == 0:
            return True, joueur
        if nb_sans_prise >= 5:
            v1 = score_total(p, 'O', regle)
            v2 = score_total(p, 'X', regle)
            if v1 > v2:
                return True, 'O'
            elif v2 > v1:
                return True, 'X'
            else:
                return True, 'N'
    elif regle == 3:
        adv = inverse(joueur)
        if not position_roi(p, adv, regle):
            return True, joueur
        if echec_et_mat(p, adv, regle):
            return True, joueur
        if pat(p, adv, regle):
            return True, joueur
        if nb_sans_prise >= 5:
            v1 = score_total(p, 'O', regle)
            v2 = score_total(p, 'X', regle)
            if v1 > v2:
                return True, 'O'
            elif v2 > v1:
                return True, 'X'
            else:
                return True, 'N'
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
            if regle == 3 and cell.upper() == 'Q':
                if 1 <= i <= 2 and 1 <= j <= 2:
                    bonus_piece += 10

            # BONUS SI PIECE PROTEGEE
            allies = "RBNQPK" if joueur == 'O' else "rbnqpk"
            is_protegee = False
            for coup in coups_possibles(p, joueur, regle):
                _, (ci, cj) = coup
                if (ci, cj) == (i, j):
                    is_protegee = True
                    break
            if is_protegee:
                bonus_piece += 2

            # MALUS SI PIECE ATTAQUEE
            is_attaquee = False
            for coup in coups_possibles(p, adv, regle):
                _, (ci, cj) = coup
                if (ci, cj) == (i, j):
                    is_attaquee = True
                    break
            if is_attaquee:
                bonus_piece -= 3

            if cell in "RBNQPK":
                score += val + bonus_piece
            elif cell in "rbnqpk":
                score -= val + bonus_piece

    # BONUS POUR MOBILITÉ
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
    print("2 = TOUR - FOU - CAVALIER - REINE-PION")
    print("3 = TOUR - FOU - CAVALIER - REINE-ROI")
    regle = int(input("Votre choix (1/2/3) : "))
    pieces = types_pieces_par_regle[regle]
    total_pieces = len(pieces)*2
    p = nouveau_plateau()

    premier = input("Qui commence ? (X pour humain, O pour IA) : ").strip().upper()
    while premier not in ['X', 'O']:
        premier = input("Veuillez choisir X ou O : ").strip().upper()

    print("Phase 1 : placement")
    for idx in range(len(pieces)):
        for tour in range(2):
            joueur_ord = ['X', 'O'] if premier == 'X' else ['O', 'X']
            j = joueur_ord[tour]
            piece_courante = pieces[idx]
            vraie_piece = piece_courante.lower() if j == 'X' else piece_courante
            print(f"{j} place {piece_courante if regle != 2 or piece_courante != 'Q' else 'Pion'}")
            afficher_plateau(p)
            if j == 'X':
                coups = coups_possibles_placement(p)
                for i, c in enumerate(coups):
                    print(f"{i}: {chr(97 + c[1])}{c[0]+1}")
                choix = int(input("Choix : "))
                p = jouer_placement(p, coups[choix], vraie_piece)
            else:
                meilleur_score = -math.inf
                meilleur_coup = None
                for coup in coups_possibles_placement(p):
                    temp = jouer_placement(p, coup, vraie_piece)
                    score = eval_heuristique(temp, regle)
                    if score > meilleur_score:
                        meilleur_score = score
                        meilleur_coup = coup
                p = jouer_placement(p, meilleur_coup, vraie_piece)

    print("Phase 2 : mouvement")
    joueur = premier
    nb_sans_prise = 0
    while True:
        afficher_plateau(p)
        fini, gagnant = victoire(p, joueur, regle, nb_sans_prise)
        if fini:
            break
        print(f"Au tour de {joueur}")
        if joueur == 'X':
            coups = coups_possibles(p, joueur, regle)
            if not coups:
                print("Aucun coup possible.")
                break
            for i, c in enumerate(coups):
                a, b = c
                print(f"{i}: {chr(97+a[1])}{a[0]+1} -> {chr(97+b[1])}{b[0]+1}")
            choix = int(input("Choix : "))
            p, prise = jouer_mouvement(p, coups[choix])
        else:
            _, coup = val_max(p, -math.inf, math.inf, 2, 'O', regle, nb_sans_prise)
            if coup is not None:
                p, prise = jouer_mouvement(p, coup)
            else:
                print("IA ne peut plus jouer.")
                break
        nb_sans_prise = 0 if prise else nb_sans_prise+1
        joueur = inverse(joueur)

    afficher_plateau(p)
    if gagnant == 'N' or gagnant is None:
        vO = score_total(p, 'O', regle)
        vX = score_total(p, 'X', regle)
        if vO > vX:
            gagnant = 'O'
        elif vX > vO:
            gagnant = 'X'
        else:
            print("Match nul !")
            return
    print(f"{gagnant} a gagné !")
    print("O = IA, X = Humain")
    if regle == 1:
        print("Règle : REINE - TOUR - FOU - CAVALIER")
    elif regle == 2:
        print("Règle : TOUR - FOU - CAVALIER - PION (Reine = pion)")
    elif regle == 3:
        print("Règle : TOUR - FOU - CAVALIER - REINE-ROI")
    print("Valeur finale IA : ", score_total(p, 'O', regle), " | Joueur : ", score_total(p, 'X', regle))

if __name__ == "__main__":
    jouer_partie()