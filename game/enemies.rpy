init python:

    class Enemy:

        def __init__(
            self,
            name,
            hp,
            attack,
            defense,
            agility,
            stamina,
            mp,
            xp_reward,
            enemy_type
        ):

            self.name = name

            self.max_hp = hp
            self.hp = hp

            self.attack = attack
            self.defense = defense

            self.agility = agility

            self.max_stamina = stamina
            self.stamina = stamina

            self.max_mp = mp
            self.mp = mp

            self.xp_reward = xp_reward

            self.enemy_type = enemy_type


        def reset(self):

            self.hp = self.max_hp

            self.stamina = self.max_stamina

            self.mp = self.max_mp


    goblin = Enemy(
        name="Goblin",

        hp=100,

        attack=12,
        defense=5,

        agility=8,

        stamina=20,
        mp=0,

        xp_reward=25,

        enemy_type="physical"
    )

    goblin_archer = Enemy(
        name="Goblin Archer",

        hp=80,

        attack=10,
        defense=3,

        agility=10,

        stamina=15,
        mp=0,

        xp_reward=15,

        enemy_type="physical"
    )