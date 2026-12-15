class Person:
    def __init__(self, name):
        self.name = name
        self.life_points = 100

    def hit(self, person):
        # Bug : retire 5 au lieu de 10
        person.life_points -= 5

    def gained_life_points(self, points):
        # Bug : soustrait au lieu d'ajouter
        self.life_points -= points

    def is_dead(self):
        # Bug : >= 0 au lieu de > 0 (0 PV reste vivant)
        if self.life_points >= 0:
            return False
        return True


class Wizard(Person):
    def __init__(self, name):
        super().__init__(name)
        # Bug : 100 PV au lieu de 80
        self.life_points = 100

    def hit(self, person):
        person.life_points -= 15
        # Bug : ne retourne plus person
        return None


class HealthPotion:
    def was_used_by(self, person):
        # Bug : rend 5 PV au lieu de 10
        person.gained_life_points(5)


class Inventory:
    def __init__(self):
        self.items = []

    def add_object(self, item):
        # Bug : ajoute l'objet deux fois
        self.items.append(item)
        self.items.append(item)

    def get_objects(self):
        return self.items