
from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random
import math
type_bloc_actuel = 1
menu_pause = None
distance_vue = 12
blocs_existants = {}
from perlin_noise import PerlinNoise
noise = PerlinNoise(octaves=3, seed=random.randint(1, 1000))
compteur_fps = 0
app = Ursina()


class voxel(Button):
    def __init__(self, position=(0,0,0), couleur_choisie=None):
        if couleur_choisie is None:
            couleur_choisie = color.hsv(120, 0.5, random.uniform(0.9, 1.0))
        
        super().__init__(
            parent=scene,
            position=position,
            model='cube',
            origin_y=0.5,
            texture='white_cube',
            color=couleur_choisie,
            highlight_color=color.lime,
            collider='box'
        )

    def input(self, key):
        if self.hovered:
            if key == 'left mouse down':
                destroy(self)

            if key == 'right mouse down':
                nouvelle_couleur = color.green
                if type_bloc_actuel == 2: nouvelle_couleur = color.brown
                if type_bloc_actuel == 3: nouvelle_couleur = color.gray
                voxel(position=self.position + mouse.normal, couleur_choisie=nouvelle_couleur)

            if key == 'enter':
                voxel(position=self.position + mouse.normal + mouse.normal)       
                

player = FirstPersonController(y=30, gravity=0)


case1 = Entity(parent=camera.ui, model='quad', scale=(0.08, 0.08), position=(-0.1, -0.4), color=color.dark_gray)
case2 = Entity(parent=camera.ui, model='quad', scale=(0.08, 0.08), position=(0, -0.4), color=color.dark_gray)
case3 = Entity(parent=camera.ui, model='quad', scale=(0.08, 0.08), position=(0.1, -0.4), color=color.dark_gray)

selecteur = Entity(parent=camera.ui, model='quad', scale=(0.09, 0.09), position=(-0.1, -0.4), color=color.rgba(255, 255, 255, 0.2))



def input(key):

    global menu_pause

    if key == 'escape':
        quit()
    
    if key == 'p':

        if menu_pause:
            destroy(menu_pause)
            menu_pause = None
            mouse.locked = True
        else:
            menu_pause = Text(text='PAUSE', origin=(0.0), scale=2, background=True)
            mouse.locked = False

    if key == 't':
        generer_arbre(mouse.world_point)

    if key == 'r':
        Entity(
            model='sphere',
            color=color.gray,
            position=mouse.world_point,
            scale=1.5,
            collider='sphere'
        )

    if key == 'shift':
        player.speed = 10
    if key == 'shift up':
        player.speed = 5

    global type_bloc_actuel

    if key == '1':
        type_bloc_actuel = 1
        selecteur.x = -0.1
    if key == '2':
        type_bloc_actuel = 2
        selecteur.x = 0
    if key == '3':
        type_bloc_actuel = 3
        selecteur.x = 0.1

    if key == 'k':
        player.position = (0, 20, 0)    

sky= Sky()

def generer_arbre(pos):
    if pos:
        for i in range(3):
            Entity(model='cube', position=(pos.x, pos.y + i, pos.z),
               texture='white_cube', color=color.brown, collider='box')
        Entity(model='cube', position=(pos.x, pos.y + 3, pos.z),
           scale=3, texture='white_cube', color=color.green, collider='box')

        
def update():
    global compteur_fps
    compteur_fps += 1
    if compteur_fps % 4 != 0:
        return
    px = int(player.x)
    pz = int(player.z)
    for x in range(px - distance_vue, px + distance_vue):
        for z in range(pz - distance_vue, pz + distance_vue):
            if (x, z) not in blocs_existants:
                hauteur = math.floor(noise([x / 40, z / 40]) * 6)
                colonne = []
                colonne.append(voxel(position=(x, hauteur, z), couleur_choisie=color.green))
                colonne.append(voxel(position=(x, hauteur - 1, z), couleur_choisie=color.brown))
                colonne.append(voxel(position=(x, hauteur - 2, z), couleur_choisie=color.gray))
                blocs_existants[(x, z)] = colonne

    pos_sol = (math.floor(player.x), math.floor(player.z))
    if pos_sol in blocs_existants:
        player.gravity = 0.5
    else:
        player.gravity = 0


    blocs_a_supprimer = []
    for pos in blocs_existants:
        dist = math.sqrt((pos[0] - player.x)**2 + (pos[1] - player.z)**2)
        if dist > distance_vue + 5:
            blocs_a_supprimer.append(pos)
    for pos in blocs_a_supprimer:
        for b in blocs_existants[pos]:
            destroy(b)
        del blocs_existants[pos]

for i in range(10):
    Entity(
        model='cube',
        position=(random.randint(-50, 50), random.randint(15, 25), random.randint(-50, 50)),
        scale=(random.randint(5, 15), 1, random.randint(5, 10)),
        color=color.rgba(255, 255, 255, 0.6),
        alpha=0.5
    )
  

app.run()