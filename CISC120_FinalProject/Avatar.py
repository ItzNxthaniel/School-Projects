# Nathaniel C. Moratto
# 12.05.24
# Player Avatar Class

import math

class Avatar:
    def __init__(self, name, health, damage, strength, classType, weapon):
        self.name = name
        self.health = health
        self.damage = damage
        self.strength = strength
        self.classType = classType
        self.weapon = weapon
        self.encounters = 0
        self.kills = 0

    def __repr__(self):
        return f"{self.name} is a {self.classType} wielding a {self.weapon}. They have {self.health} health points, hits for {self.damage} with a multiplier of {self.strength}."

    def addEncounter(self):
        self.encounters += 1

    def addKills(self):
        self.kills += 1

    def takeDamage(self, damage):
        self.health -= damage

    def calculateDamage(self):
        return math.ceil(self.damage * self.strength)