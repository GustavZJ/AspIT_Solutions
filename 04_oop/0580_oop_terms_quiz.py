"""
Kør dette program.
Tilføj oop-relaterede kommentarer til denne kode.
    Eksempler:
        class definition / klasse definition
        constructor / konstruktor
        inheritance / nedarvning
        object definition / objekt definition
        attribute / attribut
        method / metode
        polymorphism / polymorfisme
        encapsulation: protected attribute / indkapsling: beskyttet attribut
        encapsulation: protected method / indkapsling: beskyttet metode
"""


class Building:  # Class definition
    def __init__(self, area, floors, value):  # Constructer, magic function
        self.area = area  # Attribute
        self.floors = floors  # Attribute
        self._value = value  # Encapsulation: Protected attribute

    def renovate(self):  # Method, Polymorphism
        print("Installing an extra bathroom...")
        self._adjust_value(10)

    def _adjust_value(self, percentage):  # Encapsulation: Protected method
        self._value *= 1 + (percentage / 100)
        print(f'Value has been adjusted by {percentage}% to {self._value:.2f}\n')


class Skyscraper(Building):  # Class Definition, Inheritance

    def renovate(self):  # Method, Polymorphism
        print("Installing a faster elevator.")
        self._adjust_value(6)


small_house = Building(160, 2, 200000)  # Object definition
skyscraper = Skyscraper(5000, 25, 10000000)  # Object definition

for building in [small_house, skyscraper]:
    print(f'This building has {building.floors} floors and an area of {building.area} square meters.')
    building.renovate()
