import random
from os import get_inheritable
from random import randrange


class Animal:
    def __init__(self, name, sound, height, weight, legs, female):
        self.name = name
        self.sound = sound
        self.height = height
        self.weight = weight
        self.legs = legs
        self.female = female

    def __repr__(self) -> str:
        return (f"""
        Animal:
        Name: {self.name}
        Sound: {self.sound}
        Height: {self.height} cm
        Weight: {self.weight} kg
        Legs: {self.legs}
        Female: {self.female}""")

    def make_noise(self):
        print(f"{self.name}: {self.sound}")

class Dog(Animal):
    def __init__(self, name, sound, height, weight, legs, female, tail_length, hunts_sheep):
        super().__init__(name, sound, height, weight, legs, female)
        self.tail_length = tail_length
        self.hunts_sheep = hunts_sheep

    def __repr__(self) -> str:
        return (f"""
        Dog:
        Name: {self.name}
        Sound: {self.sound}
        Height: {self.height} cm
        Weight: {self.weight} kg
        Legs: {self.legs}
        Female: {self.female}
        Tail length: {self.tail_length} cm
        Hunts sheep: {self.hunts_sheep}""")

    def __add__(self, other):
        return mate(self, other)

    def wag_tail(self):
        print(f"The dog {self.name} swings it's {self.tail_length} cm long tail")


def mate(mother, father):
    if not type(mother).__name__ == "Dog" or not type(father).__name__ == "Dog":
        print("One or both parents are not dogs")
        return None
    if not mother.female or father.female:
        print("One or both of the parents have invalid gender")
        return None

    if mother.height <= father.height:
        height = random.randrange(mother.height - 5, father.height + 5)
    else:
        height = random.randrange(father.height - 5, mother.height + 5)

    if mother.weight <= father.weight:
        weight = random.randrange(mother.weight - 3, father.weight + 3)
    else:
        weight = random.randrange(father.weight - 3, mother.weight + 3)

    if mother.tail_length <= father.tail_length:
        tail_length = random.randrange(mother.tail_length - 2, father.tail_length + 2)
    else:
        tail_length = random.randrange(father.tail_length - 2, mother.tail_length + 2)

    return Dog(f"{mother.name} {father.name}", "woof", height, weight, 4, random.choice([True, False]), tail_length, False)

anton = Animal("Anton", "Meow", 25, 5, 4, False)
print(anton)
anton.make_noise()

frodo = Dog("Frodo", "Woof", 60, 15, 4, False, 20, False)
print(frodo)
frodo.make_noise()
frodo.wag_tail()

bella = Dog("Bella", "Woof", 55, 20, 4, True, 24, False)

new_dog = bella + frodo
print(new_dog)