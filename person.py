class Person:
    def __init__(self, name):
        self.name = name
        self.life_points = 100

    def hit(self, person):
        # Bug : retire 5 au lieu de 10
        person.life_points -= 5

    def is_dead(self):
        # Bug : 0 est considéré comme vivant à cause de >= 0
        if self.life_points >= 0:
            return False
        return True


class Wizard(Person):
    def __init__(self, name):
        super().__init__(name)
        # Bug : garde 100 PV au lieu de 80
        self.life_points = 100

    def hit(self, person):
        person.life_points -= 15
        # Bug : ne retourne plus person