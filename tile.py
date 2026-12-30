from dataclasses import dataclass

@dataclass(frozen=True)
class Tile:
    name: str
    short_name: str

    def sort_key(self):
        suit_order = {"Man": 0, "Pin": 1, "Sou": 2}
        honor_order = {
            "East": 0,
            "South": 1,
            "West": 2,
            "North": 3,
            "White": 4,
            "Green": 5,
            "Red": 6,
        }

        parts = self.name.split()
        if len(parts) == 2:
            return suit_order[parts[1]], int(parts[0])
        return len(suit_order), honor_order[self.name]

    def __str__(self):
        return self.short_name
