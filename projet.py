# Jeu d'échecs simplifié avec placement (phase 1) + mouvements (phase 2)
# Règles : 3 variantes de victoire (prendre tout, mettre échec, etc.)

import math
import copy

# --- Constantes ---
TAILLE = 6  # 6x6 pour simplifier
types_pieces_par_regle = {
    1: ['Q', 'R', 'B', 'N'],  # Reine, Tour, Fou, Cavalier
    2: ['R', 'B', 'N', 'Q', 'P'],  # Tour, Fou, Cavalier, Reine, Pion
    3: ['R', 'B', 'N', 'Q', 'K']  # Tour, Fou, Cavalier, Reine, Roi
}

# --- Fonctions utilitaires ---
def nouveau_plateau():
    return [['.' for _ in range(TAILLE)] for _ in range(TAILLE)]

def affiche_plateau(p):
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

def joueur_courant(plateau, total_pieces):
    count = sum(cell in "RBNQPK" for row in plateau for cell in row)
    return 'O' if count < total_pieces else 'X'

def eval_heuristique(p):
    valeurs = {'P': 1, 'N': 3, 'B': 3, 'R': 5, 'Q': 9, 'K': 100}
    score = 0
    for row in p:
        for cell in row:
            if cell in valeurs:
                score += valeurs[cell]
            elif cell.upper() in valeurs:
                score -= valeurs[cell.upper()]
    return score

def valMax(p, alpha, beta, prof, joueur, regle):
    if prof == 0 or victoire(p, joueur, regle):
        return eval_heuristique(p), 'f'

    score_max = -math.inf
    meilleur_coup = None

    for coup in coups_possibles(p, joueur):
        nouveau = jouer_mouvement(p, coup)
        score, _ = valMin(nouveau, alpha, beta, prof-1, inverse(joueur), regle)
        if score > score_max:
            score_max = score
            meilleur_coup = coup
        alpha = max(alpha, score_max)
        if alpha >= beta:
            break

    return score_max, meilleur_coup

def valMin(p, alpha, beta, prof, joueur, regle):
    if prof == 0 or victoire(p, joueur, regle):
        return eval_heuristique(p), 'f'

    score_min = math.inf
    meilleur_coup = None

    for coup in coups_possibles(p, joueur):
        nouveau = jouer_mouvement(p, coup)
        score, _ = valMax(nouveau, alpha, beta, prof-1, inverse(joueur), regle)
        if score < score_min:
            score_min = score
            meilleur_coup = coup
        beta = min(beta, score_min)
        if beta <= alpha:
            break

    return score_min, meilleur_coup

def inverse(j):
    return 'X' if j == 'O' else 'O'

def coups_possibles(p, joueur):
    # Retourne des mouvements valides (simplifiés)
    coups = []
    pieces = 'RBNQPK' if joueur == 'O' else 'rbnqpk'
    for i in range(TAILLE):
        for j in range(TAILLE):
            if p[i][j] in pieces:
                # Ajout simplifié : peut bouger dans les 4 directions si case vide ou adverse
                for di, dj in [(-1,0), (1,0), (0,-1), (0,1)]:
                    ni, nj = i+di, j+dj
                    if 0 <= ni < TAILLE and 0 <= nj < TAILLE:
                        cible = p[ni][nj]
                        if cible == '.' or (cible.islower() if joueur == 'O' else cible.isupper()):
                            coups.append(((i,j), (ni,nj)))
    return coups

def jouer_mouvement(p, coup):
    (i1,j1), (i2,j2) = coup
    new_p = copy.deepcopy(p)
    new_p[i2][j2] = new_p[i1][j1]
    new_p[i1][j1] = '.'
    return new_p

def victoire(p, joueur, regle):
    pieces_adv = 'rbnqpk' if joueur == 'O' else 'RBNQPK'
    if regle == 1:
        return all(cell not in pieces_adv for row in p for cell in row)
    elif regle == 2:
        # roi n'existe pas, on prend tout sauf pion
        return all(cell not in pieces_adv or cell.lower() == 'p' for row in p for cell in row)
    elif regle == 3:
        # roi doit être pris
        return 'k' not in [cell for row in p for cell in row] if joueur == 'O' else 'K' not in [cell for row in p for cell in row]
    return False

def jouer_partie():
    regle = int(input("Choisir règle 1, 2 ou 3 : "))
    pieces = types_pieces_par_regle[regle]
    total_pieces = len(pieces)*2
    p = nouveau_plateau()
    print("Phase 1 : placement")

    for idx in range(len(pieces)):
        for j in ['X', 'O']:
            print(f"{j} place {pieces[idx]}")
            affiche_plateau(p)
            if j == 'X':
                coups = coups_possibles_placement(p)
                for i, c in enumerate(coups):
                    print(f"{i}: {chr(97 + c[1])}{c[0]+1}")
                choix = int(input("Choix : "))
                p = jouer_placement(p, coups[choix], pieces[idx].lower())
            else:
                # IA joue
                meilleur_score = -math.inf
                meilleur_coup = None
                for coup in coups_possibles_placement(p):
                    temp = jouer_placement(p, coup, pieces[idx])
                    score = eval_heuristique(temp)
                    if score > meilleur_score:
                        meilleur_score = score
                        meilleur_coup = coup
                p = jouer_placement(p, meilleur_coup, pieces[idx])

    print("Phase 2 : mouvement")
    joueur = 'X'
    while not victoire(p, inverse(joueur), regle):
        affiche_plateau(p)
        print(f"Au tour de {joueur}")
        if joueur == 'X':
            coups = coups_possibles(p, joueur)
            for i, c in enumerate(coups):
                print(f"{i}: {chr(97+c[0][1])}{c[0][0]+1} -> {chr(97+c[1][1])}{c[1][0]+1}")
            choix = int(input("Choix : "))
            p = jouer_mouvement(p, coups[choix])
        else:
            _, coup = valMax(p, -math.inf, math.inf, 2, 'O', regle)
            if coup != 'f':
                p = jouer_mouvement(p, coup)
        joueur = inverse(joueur)

    affiche_plateau(p)
    print(f"{inverse(joueur)} a gagné !")


if __name__ == "__main__":
    jouer_partie()
