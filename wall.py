import random
from tile import Tile

def create_wall():
    wall = []

    for suit in ("Man", "Pin", "Sou"):
        for number in range(1, 10):
            for _ in range(4):
                wall.append(Tile(f"{number} {suit}", f"{number}{suit[0]}"))

    honors = [
        ("East", "E"), ("South", "S"), ("West", "W"),
        ("North", "N"), ("White", "Wh"), ("Green", "G"),
        ("Red", "R")
    ]

    for name, short_name in honors:
        for _ in range(4):
            wall.append(Tile(name, short_name))

    random.shuffle(wall)
    return wall
