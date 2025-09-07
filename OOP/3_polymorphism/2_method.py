class Animal():
    def speak(self):
        print('speaking')

class Dog(Animal):
    def speak(self):
        print('Barking')


    def speak(self,wood):
        print('speaking ',wood)


    def speak(self,wood,times):
        print('speaking ',wood * times)


d = Dog()

# d.speak()
# d.speak('woofwoof')
d.speak('woodwood',2)
    
