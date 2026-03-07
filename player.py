from dataclasses import dataclass

@dataclass
class Player:
    nome: str
    player_class: str
    forca: int
    inteligencia: int
    saude: int
    furtividade: int
    carisma: int
    