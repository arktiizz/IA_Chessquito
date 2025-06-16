import math
import copy

# --- Constantes ---
TAILLE = 4  # Plateau 4x4
types_pieces_par_regle = {
    1: ['Q', 'R', 'B', 'N'],
    2: ['R', 'B', 'N', 'Q', 'P'],
    3: ['R', 'B', 'N', 'Q', 'K']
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

def eval_heuristique(p, regle):
    valeurs_base = {'P': 1, 'N': 3, 'B': 3, 'R': 5, 'Q': 9, 'K': 100}
    score = 0

    for i, row in enumerate(p):
        for j, cell in enumerate(row):
            val = valeurs_base.get(cell.upper(), 0)

            if regle == 1:
                if cell.upper() == 'K':
                    continue
            elif regle == 2:
                if cell.upper() == 'P':
                    continue
            elif regle == 3:
                if cell.upper() == 'K':
                    val = 500
                    # Bonus si roi bien centré
                    if 1 <= i <= 2 and 1 <= j <= 2:
                        val += 10

            if cell in valeurs_base:  # Pièce IA (majuscule)
                score += val
            elif cell.upper() in valeurs_base:  # Pièce joueur (minuscule)
                score -= val

    return score



def valMax(p, alpha, beta, prof, joueur, regle):
    if prof == 0 or victoire(p, joueur, regle):
        return eval_heuristique(p, regle), 'f'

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
        return eval_heuristique(p, regle), 'f'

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
    coups = []
    pieces = 'RBNQPK' if joueur == 'O' else 'rbnqpk'
    for i in range(TAILLE):
        for j in range(TAILLE):
            if p[i][j] in pieces:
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
        return all(cell not in pieces_adv or cell.lower() == 'p' for row in p for cell in row)
    elif regle == 3:
        return 'k' not in [cell for row in p for cell in row] if joueur == 'O' else 'K' not in [cell for row in p for cell in row]
    return False

def jouer_partie():
    print("Choisir la composition des pièces :")
    print("1 = REINE - TOUR - FOU - CAVALIER")
    print("2 = TOUR - FOU - CAVALIER - REINE - PION")
    print("3 = TOUR - FOU - CAVALIER - REINE - ROI")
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
            joueur = ['X', 'O'] if premier == 'X' else ['O', 'X']
            j = joueur[tour]
            print(f"{j} place {pieces[idx]}")
            affiche_plateau(p)
            if j == 'X':
                coups = coups_possibles_placement(p)
                for i, c in enumerate(coups):
                    print(f"{i}: {chr(97 + c[1])}{c[0]+1}")
                choix = int(input("Choix : "))
                p = jouer_placement(p, coups[choix], pieces[idx].lower())
            else:
                meilleur_score = -math.inf
                meilleur_coup = None
                for coup in coups_possibles_placement(p):
                    temp = jouer_placement(p, coup, pieces[idx])
                    score = eval_heuristique(temp, regle)
                    if score > meilleur_score:
                        meilleur_score = score
                        meilleur_coup = coup
                p = jouer_placement(p, meilleur_coup, pieces[idx])

    print("Phase 2 : mouvement")
    joueur = premier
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
    print("O : IA X : IA adverse")

    if regle == 1:
        print("Règle utilisée : REINE - TOUR - FOU - CAVALIER")
    elif regle == 2:
        print("Règle utilisée : TOUR - FOU - CAVALIER - REINE - PION")
    elif regle == 3:
        print("Règle utilisée : TOUR - FOU - CAVALIER - REINE - ROI")

if __name__ == "__main__":
    jouer_partie()
