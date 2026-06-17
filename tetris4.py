import os
import time
import random
import keyboard

# ---configuration--- 
LARGEUR, HAUTEUR = 10, 20
grille_fixe = [[0 for x in range(LARGEUR)] for y in range(HAUTEUR)]
# Liste des formes (coordonnées relatives)
FORMES = [
    [(0,0), (0,1), (1,0), (1,1)], # Carré
    [(0,0), (0,1), (0,2), (0,3)], # barre
    [(0,0), (1,0), (1,1), (2,1)], # S
    [(0,1), (1,1), (1,0), (2,0)], # Z
    [(0,0), (1,0), (2,0), (1,1)], # T
]

def dessiner(piece_actuelle, py, px):
    """Affiche la grille et la pièce qui tombe"""
    os.system('cls' if os.name == 'nt' else 'clear')
    print ("--- TETRIS 4 ---")
    print("Flèches: Gauche, Droite, Bas")

    for y in range(HAUTEUR):
        ligne_str = "|"
        for x in range(LARGEUR):
            # On vérifie si c'est un bloc fixé ou la piece actuelle
            est_piece = any(y == py + dy and x == px + dx for dy, dx in piece_actuelle)
            if grille_fixe[y][x] == 1 or est_piece:
                ligne_str += "[@]"
            else:
                ligne_str += "  "
        print(ligne_str + "|")
    print("-" * (LARGEUR * 3 + 2))

def collision(piece, py, px):
    """Vérifie si la pièce touche un mur ou un autre bloc"""
    for dy, dx in piece:
        ny, nx = py + dy, px + dx
        if nx < 0 or nx >= LARGEUR or ny >= HAUTEUR:
            return True
        if ny >= 0 and grille_fixe[ny][nx] == 1:
            return True
    return False

def jouer(): 
    while True:
        # Choisir une forme et position de départ
        forme = random.choice(FORMES)
        px, py = 4, 0

        # Si ça bloque dès le début : Game Over
        if collision(forme, py, px):
            print("GAME OVER !")
            break

        while True:
            # --- CONTRÔLES ---
            if keyboard.is_pressed('left') and not collision(forme, py, px - 1):
                px -= 1
            if keyboard.is_pressed('right') and not collision(forme, py, px + 1):
                px += 1
            if keyboard.is_pressed('down') and not collision(forme, py +1, px):
                py += 1

            # --- CHUTE AUTOMATIQUE---
            if not collision(forme, py + 1, px):
                py+= 1
            else:
                # On fige la pièce dans la grille
                for dy, dx in forme:
                    if 0 <= py + dy < HAUTEUR:
                        grille_fixe[py + dy][px + dx] = 1
                break # On sort pour créer la pièce suivante

            dessiner(forme, py, px)
            time.sleep(0.1) # Vitesse du jeu

if __name__ == "__main__":
    jouer()           
  
