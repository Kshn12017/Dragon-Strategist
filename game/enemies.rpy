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


    # Enemy prototypes registry. Use `spawn_enemy` to create distinct instances.
    enemy_prototypes = {}

    enemy_prototypes["goblin"] = {
        "name": "Goblin",
        "hp": 100,
        "attack": 12,
        "defense": 5,
        "agility": 8,
        "stamina": 20,
        "mp": 0,
        "xp_reward": 25,
        "enemy_type": "physical",
    }

    enemy_prototypes["goblin_archer"] = {
        "name": "Goblin Archer",
        "hp": 80,
        "attack": 10,
        "defense": 3,
        "agility": 10,
        "stamina": 15,
        "mp": 0,
        "xp_reward": 15,
        "enemy_type": "physical",
    }

    def spawn_enemy(prototype_key):

        data = enemy_prototypes.get(prototype_key)

        if data is None:
            return None

        return Enemy(
            name=data["name"],
            hp=data["hp"],
            attack=data["attack"],
            defense=data["defense"],
            agility=data["agility"],
            stamina=data["stamina"],
            mp=data["mp"],
            xp_reward=data["xp_reward"],
            enemy_type=data["enemy_type"],
        )

    def spawn_enemies(list_of_keys):
        """Given a list of prototype keys, return a list of Enemy instances."""
        enemies = []
        for key in list_of_keys:
            e = spawn_enemy(key)
            if e is not None:
                enemies.append(e)
        return enemies