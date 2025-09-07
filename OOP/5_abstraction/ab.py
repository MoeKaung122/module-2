from abc import ABC,abstractmethod



class Bird(ABC):
    @abstractmethod
    def eat(self):
        print('bird is eating')


    def fly(self):
        print('bird is flying')


class Engle(Bird):
    def eat(self):
        print('engle is eating')


    def fly(self):
        print('engle is flying')




e = Engle()
e.eat()
e.fly()

