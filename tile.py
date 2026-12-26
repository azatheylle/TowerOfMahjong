from dataclasses import dataclass

@dataclass(frozen=True)
class Tile:
    name: str
    short_name: str

    def __str__(self):
        return self.short_name
