from Bonus.animal import Animal
from Bonus.pet import Pet


class Cat(Animal, Pet):
    def __init__(self, name=""):
        super().__init__(4)
        self.name = name

    def getName(self):
        return self.name

    def setName(self,name):
        self.name = name

    def play(self):
        print("Cat plays")

    def eat(self):
        print("Cat eating")