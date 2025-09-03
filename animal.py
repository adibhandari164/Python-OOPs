class Animal:
    def __init__(self, species, age, color):
        self.species = species
        self.age = age
        self.color = color
    
    def eat(self):
        print(f"The {self.color} {self.species} is eating.")