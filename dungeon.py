from os import name
import random as rd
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

  monstruos_vida = {"Dragon": 40,
                    "Ogro": 20,
                    "Duende": 10,
                    "Fantasma": 15,
                    "Lich": 20,
                    "Cerdo": 5}
  def enemigo(self):
    random1 = rd.randint(0,5)
    random2 = rd.randint(0,11)
    posicion = rd.randint(0,11)
    monstruo = rd.choice(list(self.monstruos_daño.keys()))
    self.tamaño[random2].append(monstruo)#probablemente lo modifique a solo este el nombre y ya con el diccionario checo el daño pero por ahora esta bien.
    self.tamaño[random2].append(self.monstruos_daño[monstruo])
    return monstruo, posicion

  def daño(self, monstruo):
    if monstruo in self.monstruos_daño:
      self.daño = self.monstruos_daño[monstruo]
      return self.daño
    else:
        return 0
  def vida(self,monstruo):
    if monstruo in self.monstruos_vida:
      self.vida = self.monstruos_vida[monstruo]
      return self.vida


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
  def daño_vida(self,daño,vida):
    self.daño = daño
    self.vida = vida
    return self.daño, self.vida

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
    daño = self.enemigo_obj.daño(enemigo)
    self.daño = daño
    vida = self.enemigo_obj.vida(enemigo)
    self.vida = vida
    return enemigo, posicion, daño,vida

  def personaje(self,name,vida):
    self.personaje_obj = Personajes(name,vida)#meter arma
    nombre = self.personaje_obj.mostrar_datos(name,vida,None)
    self.personaje_obe = nombre
    daño, vida = self.personaje_obj.daño_vida(10,20)
    self.daño = daño
    self.vida = vida
    return nombre,daño,vida

  def movimiento(self,movimiento,objeto):
    super().movimientos(objeto, movimiento)
  def checkstatus(self):
    print(self.enemig_obe)
    print(self.personaje_obe)
    super().checkstatusof(self.enemig_obe, self.personaje_obe)
    if super().checkstatusof(self.enemig_obe, self.personaje_obe) == True:
      print("Te encontraste con un enemigo")
      movimiento = input("que quieres hacer ????")
      if movimiento == "atacar":
        print("has atacado al enemigo")
        print(self.enemigo_obj.vida)
        self.enemigo_obj.vida -= 10
        print(self.enemigo_obj.vida)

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

print("Dungeon hunter 1")
juego = Juego("juego1","juego de prueba")
enemigo, posicion, daño,vida = juego.enemigo("quest1","mata a los monstruos")
print(enemigo)
print(posicion)
print(daño)
print(vida)
juego.añadir(enemigo,posicion)
nombre,daño,vida = juego.personaje("Yo", 100)
juego.añadir(nombre,0)
juego.mostrar_mapa()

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
  #poner que cada instancia guarde la vida y ataque en la clase de juego para poder usar batalla y que el ataque dañe a las personas