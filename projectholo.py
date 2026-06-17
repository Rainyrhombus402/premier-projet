from ursina import *
from math import atan2

app = Ursina()

input_handler.bind('w', 'z')
input_handler.bind('a', 'q')
input_handler.bind('s', 's')
input_handler.bind('d', 'd')

window.title ="mon jeux façon holo"
window.bordeless = False

joueur = Entity(model='circle', color=color.green, scale=(0.6, 0.6), position=(0, 0))
joueur.vecteur_direction = Vec2(1, 0)

liste_ennemis = []


liste_ennemis.append(Entity(model='circle', color=color.red, scale=(0.4, 0.4), position=(4, 2)))

def attaquer_flamme():

    angle_attaque = atan2(joueur.vecteur_direction.y, joueur.vecteur_direction.x) * 180 / 3.14159
    flamme = Entity(
        model='quad',
        color=color.red,
        scale=(0.1, 0.4),
        origin=(-0.5, 0),
        position=joueur.position,
        rotation_z=-angle_attaque
    )
    
    flamme.animate_scale((1.5, 0.7), duration=0.16, curve=curve.out_expo)
    flamme.animate_rotation_z(flamme.rotation_z - 90, duration=0.16)

    destroy(flamme, delay=0.16)

    for ennemi in liste_ennemis:
        if distance(flamme.position, ennemi.position) < 1.9:
            print("l'ennemi subit le courroux des flamme noire et rouge !")
            direction_repoussement = (ennemi.position - joueur.position).normalized()
            ennemi.position += direction_repoussement * 0.8

    invoke(boucle_attaque_automatique, delay=0.5)

invoke(boucle_attaque_automatique, delay=0.4)

def update():
    deplacement = Vec2(0, 0)
    if 'left stick x' in held_keys: deplacement.x += held_keys['left stick x']
    if 'left stick y' in held_keys: deplacement.y += held_keys['left stick y']
  
    if held_keys['d']: deplacement.x += 5
    if held_keys['q']: deplacement.x -= 5
    if held_keys['z']: deplacement.y += 5
    if held_keys['s']: deplacement.y -= 5
    if deplacement.length() > 0:
        joueur.vecteur_direction = deplacement.normalized()
        joueur.position += joueur.vecteur_direction * 5 * time.dt

    for ennemi in liste_ennemis:
        direction = (joueur.position - ennemi.position).normalized()
        ennemi.position += direction * 2 * time.dt 
        if distance(joueur.position, ennemi.position) < 0.55:
            print("vous subisser des dégâts !")

    if held_keys['space']:
        attaquer_flamme()     

app.run()