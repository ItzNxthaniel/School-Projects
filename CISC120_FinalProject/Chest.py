# Nathaniel C. Moratto
# 12.05.24
# Loot Chest Class

class Chest:
    def __init__(self, lootType, changeInPoints):
        self.lootType = lootType
        self.changeInPoints = changeInPoints

    def __repr__(self):
        return f"{self.lootType} Potion changing {self.lootType.lower()} points by {self.changeInPoints}."

    def getType(self):
        return "Chest"