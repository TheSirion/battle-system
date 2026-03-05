from fighter import Fighter


class Player(Fighter):
    def __init__(
        self,
        name: str,
        level: int,
        health: int,
        attack: int,
        defense: int,
        sp_attack: int,
        sp_defense: int,
        speed: int,
        element: str,
        skills: list,
    ):
        super().__init__(
            name,
            level,
            health,
            attack,
            defense,
            sp_attack,
            sp_defense,
            speed,
            element,
            skills,
        )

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
        self.xp = 0
        self.items = []
