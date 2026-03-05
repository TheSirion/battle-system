class Fighter:
    def __init__(
        self,
        name: str,
        level: int = 1,
        health: int = 100,
        attack: int = 10,
        defense: int = 10,
        sp_attack: int = 10,
        sp_defense: int = 10,
        speed: int = 10,
        element: str = "normal",
        skills: list = [],
    ):
        self.name = name
        self.level = level
        self.health = health
        self.attack = attack
        self.defense = defense
        self.sp_attack = sp_attack
        self.sp_defense = sp_defense
        self.speed = speed
        self.element = element
        self.skills = skills
