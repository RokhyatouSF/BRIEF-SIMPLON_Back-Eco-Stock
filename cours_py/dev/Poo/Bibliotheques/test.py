class Robot:
    def __init__(self, nom, batterie):
        self.nom = nom
        self.batterie = batterie

    def __str__(self):
        return f" str {self.nom} a {self.batterie}% de batterie"

    def __repr__(self):
        return f"repr Robot(nom='{self.nom}', batterie={self.batterie})"

r = Robot("Robo", 50)

print(r)       # utilise __str__ → Robo a 50% de batterie
repr(r)        # utilise __repr__ → Robot(nom='Robo', batterie=50)