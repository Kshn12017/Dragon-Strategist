init python:

    class Companion:

        def __init__(
            self,
            name,
            hp,
            attack,
            defense,
            agility
        ):

            self.name = name

            self.max_hp = hp
            self.hp = hp

            self.attack = attack

            self.defense = defense

            self.agility = agility
            self.status_effects = {}


    first_waifu = Companion(

        name="Knight",

        hp=120,

        attack=15,

        defense=8,

        agility=6
    )