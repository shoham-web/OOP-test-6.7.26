from abc import ABC, abstractmethod


class Animal(ABC):
    def __init__(self, legs):
        self.legs = legs

    @abstractmethod
    def eat(self):
        pass


    def walk(self):
        print("Walking")


