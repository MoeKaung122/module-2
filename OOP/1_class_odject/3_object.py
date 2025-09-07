class Species:
    name = 'Human'
    height = 170  
    age = 80
    food = 'rice'

    def eat(self):
        print(self.name ,'Eating...', self.food)

s = Species()

s.eat()
    