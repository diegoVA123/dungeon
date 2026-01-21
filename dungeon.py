from os import name
import random as rd
import pygame
class Dungeon():
  armas = ["Espada de hierro","Arco","libro de magia","Baculo","Ojo mistico","roca"]
  def __init__(self, name, description):
      self.name = name
      self.description = description
      self.tamaño = [[],[],[],[],
                     [],[],[],[],
                     [],[],[],[]]

  def añadir(self,objeto,posicion):
    self.tamaño[posicion].append(objeto)
  def remover2(self,objeto,posicion):
    self.tamaño[posicion].remove(objeto)
  def posicion(self,objeto):
    for i in range(len(self.tamaño)):
      if objeto in self.tamaño[i]:
        posicion = i
    return posicion

  def checkstatusof(self, enemigo, personaje):
    print(enemigo)
    print(personaje)
    print("oficial")
    print(self.tamaño)

    for i in range(len(self.tamaño)):
        if enemigo in self.tamaño[i] and personaje in self.tamaño[i]:
            print("⚔️ BATALLA ⚔️")
            return True

    print("no hay status")
    return False



  def movimientos(self,objeto,posicion):
    print(objeto)
    print("si esta llegando a la funcion")
    posicion = 0
    for i, objetoss in enumerate(self.tamaño):
      print(objetoss)
      if objeto in objetoss:
        posicion = i + posicion
        print(posicion)
        posicion_of = i
        self.tamaño[posicion_of].remove(objeto)
        print(f"abajo vamos {posicion_of}")
    self.tamaño[posicion].append(objeto)

  def mostrar_mapa(self):
    for i in range(0,len(self.tamaño),3):
      print(self.tamaño[i],self.tamaño[i+1],self.tamaño[i+2])

  def posicion2(self, objeto):
    posicion_of = 0
    for i, objetoss in enumerate(self.tamaño):
      if objeto in objetoss:
        posicion_of = i
    return posicion_of
  def regresar_mapa(self):
    return self.tamaño


  #
  # def stats(self,daño,vida):
  #   self.daño = daño
  #   self.vida = vida

  # def monstruo(self):
  #     num = rd.randint(0,5)
  #     num2 = rd.randint(0,5)
  #     self.tamaño[num].append(self.monstruos[num2])
  # def loot(self):
  #   num1 = rd.randint(0,5)
  #   self.tamaño[num1].append(self.armas[num1])
  #   return self.tamaño[num1]
class Enemigos(Dungeon):
  monstruos_daño = {"Dragon": 20,
                    "Ogro": 10,
                    "Duende": 2,
                    "Fantasma": 5,
                    "Lich": 25,
                    "Cerdo": 1}
  def enemigo(self):
    random1 = rd.randint(0,5)
    random2 = rd.randint(0,11)
    posicion = rd.randint(0,11)
    monstruo = rd.choice(list(self.monstruos_daño.keys()))
    self.tamaño[random2].append(monstruo)#probablemente lo modifique a solo este el nombre y ya con el diccionario checo el daño pero por ahora esta bien.
    self.tamaño[random2].append(self.monstruos_daño[monstruo])
    return monstruo, posicion


class Personajes(Dungeon):
  def mostrar_datos(self,name,vida,objetos = None):#este sera mi init por ahora
    self.name = name
    self.vida = vida
    nombre = self.name

    if objetos is None:
      objetos = []
    self.objetos = objetos
    #objetos = self.objetos or None
    return nombre, vida
  def añadir_objeto(self,objeto):
    self.objetos.append(objeto)

  def loot(self,item):
    self.item = item
    print(self.item)
  def remover(self,objeto,posicion):
    self.tamaño[posicion].remove(objeto)


class Juego(Dungeon):
  def __init__(self, name, description , enemigo_obe = None, personaje_obe = None):
      super().__init__(name, description)
      self.name = name
      self.description = description
      self.enemig_obe = enemigo_obe
      self.personaje_obe = personaje_obe
  def enemigo(self,enemigo,enemigo2):
    self.enemigo_obj = Enemigos(enemigo, enemigo2)  # guardas la instancia
    enemigo, posicion = self.enemigo_obj.enemigo()#crea la instancia esta funcion y la pone como enemigo_obj.enemigo
    self.enemig_obe = enemigo
    return enemigo, posicion
  def personaje(self,name,vida):
    self.personaje_obj = Personajes(name,vida)#meter arma
    nombre = self.personaje_obj.mostrar_datos(name,vida,None)
    self.personaje_obe = nombre
    return nombre
  def movimiento(self,movimiento,objeto):
    super().movimientos(objeto, movimiento)


  def checkstatus(self):
    print(self.enemig_obe)
    print(self.personaje_obe)
    return super().checkstatusof(self.enemig_obe, self.personaje_obe)




    #self.personaje_obj.loot(personaje)
  def remover(self,objeto,posicion):
    self.personaje_obj.remover(objeto,posicion)
  def remover_character(self,objeto,posicion):
    # FIX: This method should operate on Juego's own map (self.tamaño), not personaje_obj's map.
    super().remover2(objeto,posicion)
  def posicion(self, objeto):
    # FIX: This method has an undefined variable 'mov'. If it's meant to find position on the game map, use super()
    # For now, it's not in the error path, so leaving the original problematic call.
    return self.personaje_obj.posicion(objeto,'mov')

  def posicion2(self, objeto):
    # FIX: This method should operate on Juego's own map (self.tamaño), not personaje_obj's map.
    return super().posicion2(objeto)

# pygame.init()
# screen = pygame.display.set_mode((1280, 720))
# clock = pygame.time.Clock()
# tile_size = 40
# img1 = pygame.image.load("tile1 (1).png")
# img2 = pygame.image.load("tile2 (1).png")
# img3 = pygame.image.load("skull (1).png")
# img4 = pygame.image.load("treasure (1).png")
# fondo = pygame.Surface((1280, 720))
# tile_green = pygame.transform.scale(img1, (tile_size, tile_size))
# tile_grey = pygame.transform.scale(img2, (tile_size, tile_size))
# skull = pygame.transform.scale(img3, (tile_size, tile_size))
# treasure = pygame.transform.scale(img4, (tile_size, tile_size))
# running = True
# screen.blit(tile_green, (0, 0))

# while running:
#     # poll for events
#     # pygame.QUIT event means the user clicked X to close your window
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False

#     # fill the screen with a color to wipe away anything from last frame
#     #screen.fill("purple")

#     # RENDER YOUR GAME HERE
#     for i in range(0, 1280, tile_size):
#         for j in range(0, 720, tile_size):
#             if (i + j) // tile_size % 2 == 0:
#                 screen.blit(tile_green, (i, j))
#             else:
#                 screen.blit(tile_grey, (i, j))
#     img1.fill((255, 255, 255)) # Fondo blanco
#     # flip() the display to put your work on screen
#     pygame.display.flip()

#     clock.tick(60)  # limits FPS to 60

# pygame.quit()

print("Dungeon hunter 1")
juego = Juego("juego1","juego de prueba")
enemigo, posicion = juego.enemigo("quest1","mata a los monstruos")
juego.añadir(enemigo,posicion)
nombre = juego.personaje("Yo", 100)
juego.añadir(nombre,0)
juego.mostrar_mapa()
mapa = juego.regresar_mapa()
print("--------------------")
print(mapa)
print("--------------------")
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
tile_size = 40
img1 = pygame.image.load("tile1 (1).png")
img2 = pygame.image.load("tile2 (1).png")
img3 = pygame.image.load("skull (1).png")
img4 = pygame.image.load("treasure (1).png")
fondo = pygame.Surface((1280, 720))
tile_green = pygame.transform.scale(img1, (tile_size, tile_size))
tile_grey = pygame.transform.scale(img2, (tile_size, tile_size))
skull = pygame.transform.scale(img3, (tile_size, tile_size))
treasure = pygame.transform.scale(img4, (tile_size, tile_size))
running = True
screen.blit(tile_green, (0, 0))

def main():
    movimiento = input("que quieres hacer?")
    if(movimiento == "arriba"):
      ps = juego.posicion2(nombre)
      print(f"posicion: {ps}")
      nueva_mov= ps -3
      juego.remover_character(nombre,ps)
      juego.añadir(nombre,nueva_mov)
      juego.movimiento(nueva_mov,nombre)
      juego.checkstatus()
    elif(movimiento == "abajo"):
      ps = juego.posicion2(nombre)
      print(f"posicion: {ps}")
      nueva_mov= ps + 3
      juego.remover_character(nombre,ps)
      juego.añadir(nombre,nueva_mov)
      juego.movimiento(nueva_mov,nombre)
      juego.checkstatus()
      #juego.mostrar_mapa()
    elif(movimiento == "derecha"):
      ps = juego.posicion2(nombre)
      print(f"posicion: {ps}")
      nueva_mov= ps + 1
      juego.remover_character(nombre,ps)
      juego.añadir(nombre,nueva_mov)
      juego.movimiento(nueva_mov,nombre)
      juego.checkstatus()
    elif(movimiento == "izquierda"):
      ps = juego.posicion2(nombre)
      print(f"posicion: {ps}")
      nueva_mov= ps - 1
      juego.remover_character(nombre,ps)
      juego.añadir(nombre,nueva_mov)
      juego.movimiento(nueva_mov,nombre)
      juego.checkstatus()
    juego.mostrar_mapa()

def trazadomapa():
    # Obtenemos el ancho de la imagen para saber cuánto movernos
    ancho_tile = tile_grey.get_width()
    alto_tile = tile_grey.get_height()
    columnas = 3
    main() 

    for i in range(len(mapa)): 
        # Multiplicamos i por el ancho para que no se encimen
        fila_x = i % columnas
        fila_y = i // columnas
        coord_x = fila_x * ancho_tile
        coord_y = fila_y * alto_tile
        if mapa[i] != []:
          screen.blit(skull, (coord_x, coord_y))
        else: 
          screen.blit(tile_grey, (coord_x, coord_y))
while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    #screen.fill("purple")

    # RENDER YOUR GAME HERE
    trazadomapa()

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()
#juego.enemigo_obj.mostrar_mapa()  #  ahora sí estás accediendo al objeto creado
#juego.personaje("quest1","mata a los monstruos")
#juego.personaje_obj.mostrar_datos("finn",100)
#juego.personaje_obj.mostrar_mapa()


# quest = Dungeon("quest1","mata a los monstruos")

# quest.monstruo()
# arma = quest.loot()
# Personaje = Personaje("Yo","mata monstruos")
# Personaje.loot(arma)

# print(quest.tamaño)
print("estas dentro")
while True:
  def main():
    movimiento = input("que quieres hacer?")
    if(movimiento == "arriba"):
      ps = juego.posicion2(nombre)
      print(f"posicion: {ps}")
      nueva_mov= ps -3
      juego.remover_character(nombre,ps)
      juego.añadir(nombre,nueva_mov)
      juego.movimiento(nueva_mov,nombre)
      juego.checkstatus()
    elif(movimiento == "abajo"):
      ps = juego.posicion2(nombre)
      print(f"posicion: {ps}")
      nueva_mov= ps + 3
      juego.remover_character(nombre,ps)
      juego.añadir(nombre,nueva_mov)
      juego.movimiento(nueva_mov,nombre)
      juego.checkstatus()
      #juego.mostrar_mapa()
    elif(movimiento == "derecha"):
      ps = juego.posicion2(nombre)
      print(f"posicion: {ps}")
      nueva_mov= ps + 1
      juego.remover_character(nombre,ps)
      juego.añadir(nombre,nueva_mov)
      juego.movimiento(nueva_mov,nombre)
      juego.checkstatus()
    elif(movimiento == "izquierda"):
      ps = juego.posicion2(nombre)
      print(f"posicion: {ps}")
      nueva_mov= ps - 1
      juego.remover_character(nombre,ps)
      juego.añadir(nombre,nueva_mov)
      juego.movimiento(nueva_mov,nombre)
      juego.checkstatus()
    juego.mostrar_mapa()
    #mañana arrglar movimiento de personaje
    # Example file showing a basic pygame "game loop"
  # pygame setup
