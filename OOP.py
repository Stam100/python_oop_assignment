class Artists:
    def __init__(self, name, country):
        self.name = name
        self.country = country

    def hiphop(self):
        print(f"{self.name} is a hip hop artist from {self.country}.")

    def r_n_b(self):
        print(f"{self.name} rocks RnB all the way from {self.country}.")

person1 = Artists("Pop Smoke","USA")
person2 = Artists("Justin Timberlake", "UK")
person3 = Artists("Rihanna", "Barbados")

person1.hiphop()
person2.r_n_b()
person3.r_n_b()

class Music_class(Artists):
    def print_name(self):
        print(f"{self.name} is a music student from {self.country}")

student1 = Music_class("Jane", "Kenya")
student1.print_name()

class Songs:
    def __init__(self, name, year: int):
        self.name = name
        self.year = year

    def hiphop(self):
        print(f"{self.name} is a hip hop song produced in {self.year}.")

    def r_n_b(self):
        print(f"{self.name} is an RnB song produced in {self.year}.")

track1 = Songs("Tapout", 2013)

for x in (person1, track1):
    x.hiphop()