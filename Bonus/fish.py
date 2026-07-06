from Bonus.animal import Animal
from Bonus.pet import Pet


class Fish(Animal,Pet):


        def __init__(self,):
            super().__init__(0)
            self.name = ""

        def getName(self):
            return self.name

        def setName(self, name):
            self.name = name

        def play(self):
            print("Fish plays")

        def eat(self):
            print("Fish eating")

        def walk(self):
            print("Fish cannot walk")