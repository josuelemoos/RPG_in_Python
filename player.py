from dataclasses import dataclass, field

@dataclass
class Player:
    nome: str
    player_class: str
    forca: int
    inteligencia: int
    saude: int
    furtividade: int
    carisma: int
    hp: int = 30
    hpMAX: int = 30
    exp: int = 0
    expMAX: int = 100
    level: int = 1