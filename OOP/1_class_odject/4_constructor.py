class Species:
    def __init__(self,name,height,age,food):
          self.name = name
          self.height = height
          self.age = age
          self.food = food
    

    def eat(self):
        print(self.name ,'Eating...', self.food)

    def ayat(self):
        print(self.name ,'is', self.height)

# s = Species()

# s.eat()

mam = Species( 'mgmg', 180 , 30 ,'hoddle')
mam.eat()
mam.ayat()

woman = Species( 'hal hal', 150 , 20 ,'rice')
woman.eat()
woman.ayat()