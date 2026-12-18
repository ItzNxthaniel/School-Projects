# Nathaniel C. Moratto
# 12.05.24
# Enemy Class

import random

enemy_names = [
    "Shadow Fiend", "Bonecrusher", "Night Stalker", "Razor Fang", "Doom Bringer",
    "Blood Reaper", "Frost Warden", "Dark Enchantress", "Venom Viper", "Ruthless Marauder",
    "Ghoul King", "Spectral Banshee", "Blight Bringer", "Crimson Raider", "Phantom Slayer",
    "Void Crawler", "Death Whisper", "Inferno Drake", "Chaos Brute", "Iron Warden",
    "Thunder Wraith", "Black Widow", "Nether Phantom", "Skull Crusher", "Razor Talon",
    "Abyss Lord", "Flesh Ripper", "Shadow Assassin", "Blood Wraith", "Dark Prowler",
    "Vile Beast", "Gloom Reaver", "Soul Devourer", "Bone Widow", "Death Scythe",
    "Vortex Shade", "Hex Fiend", "Grim Lurker", "Venomancer", "Dire Wolf",
    "Savage Warlord", "Wicked Sorcerer", "Plague Herald", "Storm Howler", "Bleak Gargoyle",
    "Frostbite Lurker", "Iron Golem", "Shadow Sorceress", "Tomb Keeper", "Hellfire Demon"
]

class Enemy:
    def __init__(self):
        self.name = enemy_names[random.randint(0, len(enemy_names) - 1)]
        self.damage = random.randint(5, 25)
        self.health = random.randint(30, 50)

    def __repr__(self):
        return f"{self.name} with {self.health} health points. Hits for {self.damage} points."

    def getType(self):
        return "Enemy"

    def takeDamage(self, damage):
        self.health -= damage