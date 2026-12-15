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
            enemy_type,
            skills=None,
            basic_attack_skill=None,
            is_boss=False,
            primary_element=None,
            elemental_multipliers=None,
            shield_element=None,
            shield_durability=None,
            level=1,
            tier="low",
            loot_table=None,
            gold_reward=0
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
            self.gold_reward = gold_reward
            self.level = level
            self.tier = tier
            self.loot_table = loot_table or []

            self.enemy_type = enemy_type
            self.primary_element = primary_element or enemy_type
            self.elemental_multipliers = dict(
                elemental_multipliers or {}
            )

            self.skills = skills or []
            self.status_effects = {}
            self.skill_cooldowns = {}

            self.basic_attack_skill = (
                basic_attack_skill
            )

            self.is_boss = is_boss
            self.shield_element = (
                shield_element or self.primary_element
                if is_boss else None
            )
            if is_boss:
                self.max_shield_durability = (
                    shield_durability or max(1, hp // 2)
                )
            else:
                self.max_shield_durability = 0
            self.shield_durability = self.max_shield_durability


        def reset(self):

            self.level = getattr(self, "level", 1)
            self.tier = getattr(self, "tier", "low")
            self.gold_reward = getattr(self, "gold_reward", 0)
            self.loot_table = getattr(self, "loot_table", [])
            self.primary_element = getattr(
                self,
                "primary_element",
                self.enemy_type
            )
            self.elemental_multipliers = getattr(
                self,
                "elemental_multipliers",
                {}
            )
            self.is_boss = getattr(self, "is_boss", False)
            self.shield_element = getattr(
                self,
                "shield_element",
                self.primary_element if self.is_boss else None
            )
            self.max_shield_durability = getattr(
                self,
                "max_shield_durability",
                max(1, self.max_hp // 2) if self.is_boss else 0
            )

            self.hp = self.max_hp

            self.stamina = self.max_stamina

            self.mp = self.max_mp
            self.shield_durability = self.max_shield_durability
            self.status_effects = {}
            self.skill_cooldowns = {}


    # Enemy prototypes registry. Use `spawn_enemy` to create distinct instances.
    enemy_prototypes = {}
    enemy_tiers = {
        "low": (1, 30),
        "mid": (31, 60),
        "endgame": (61, 100),
    }
    enemy_region_bands = {
        "beginning": {
            "low": (1, 10),
        },
        "frontier": {
            "low": (11, 30),
            "mid": (31, 60),
        },
        "late_game": {
            "endgame": (61, 100),
        },
    }
    enemy_stat_growth = {
        "hp": 0.05,
        "attack": 0.03,
        "defense": 0.025,
        "agility": 0.02,
        "stamina": 0.04,
        "mp": 0.04,
        "xp_reward": 0.08,
        "gold_reward": 0.08,
        "shield_durability": 0.05,
    }

    enemy_prototypes["goblin"] = {
        "name": "Goblin",
        "tier": "low",
        "base_level": 1,
        "hp": 100,
        "attack": 12,
        "defense": 5,
        "agility": 8,
        "stamina": 20,
        "mp": 0,
        "xp_reward": 25,
        "enemy_type": "physical",
        "primary_element": "physical",
        "elemental_multipliers": {"fire": 1.5},
        "loot_table": [
            {"item": "goblin_fang", "chance": 0.65, "min": 1, "max": 2},
        ],
        "skills": ["goblin_bash", "goblin_regroup", "weaken"],
        "basic_attack_skill": "basic_attack",
    }

    enemy_prototypes["goblin_archer"] = {
        "name": "Goblin Archer",
        "tier": "low",
        "base_level": 1,
        "hp": 80,
        "attack": 10,
        "defense": 3,
        "agility": 10,
        "stamina": 15,
        "mp": 0,
        "xp_reward": 15,
        "enemy_type": "physical",
        "primary_element": "physical",
        "loot_table": [
            {"item": "goblin_fang", "chance": 0.45, "min": 1, "max": 1},
        ],
        "skills": ["goblin_shot", "goblin_regroup", "weaken"],
        "basic_attack_skill": "basic_attack",
    }

    enemy_prototypes["tide_adept"] = {
        "name": "Tide Adept",
        "tier": "mid",
        "base_level": 31,
        "hp": 280,
        "attack": 20,
        "defense": 12,
        "agility": 15,
        "stamina": 28,
        "mp": 56,
        "xp_reward": 100,
        "enemy_type": "water",
        "primary_element": "water",
        "elemental_multipliers": {"fire": 1.5},
        "loot_table": [
            {"item": "tide_scale", "chance": 0.6, "min": 1, "max": 2},
        ],
        "skills": [
            "water_bolt",
            "fireball",
            "armor_shatter",
            "goblin_regroup",
        ],
        "basic_attack_skill": "basic_attack",
    }

    enemy_prototypes["stone_warden"] = {
        "name": "Stone Warden",
        "tier": "mid",
        "base_level": 31,
        "hp": 340,
        "attack": 25,
        "defense": 18,
        "agility": 10,
        "stamina": 44,
        "mp": 24,
        "xp_reward": 135,
        "enemy_type": "earth",
        "primary_element": "earth",
        "elemental_multipliers": {"wind": 1.5},
        "loot_table": [
            {"item": "stone_core", "chance": 0.55, "min": 1, "max": 2},
        ],
        "skills": [
            "earth_spike",
            "goblin_bash",
            "rending_claw",
            "goblin_regroup",
        ],
        "basic_attack_skill": "basic_attack",
    }

    enemy_prototypes["storm_harpy"] = {
        "name": "Storm Harpy",
        "tier": "endgame",
        "base_level": 61,
        "hp": 470,
        "attack": 36,
        "defense": 20,
        "agility": 25,
        "stamina": 48,
        "mp": 72,
        "xp_reward": 360,
        "enemy_type": "lightning",
        "primary_element": "lightning",
        "elemental_multipliers": {"earth": 1.5},
        "loot_table": [
            {"item": "storm_feather", "chance": 0.6, "min": 1, "max": 2},
        ],
        "skills": [
            "lightning_arc",
            "wind_cutter",
            "fireball",
            "rending_claw",
            "goblin_regroup",
        ],
        "basic_attack_skill": "basic_attack",
    }

    enemy_prototypes["glacier_mage"] = {
        "name": "Glacier Mage",
        "tier": "mid",
        "base_level": 31,
        "hp": 300,
        "attack": 22,
        "defense": 12,
        "agility": 18,
        "stamina": 24,
        "mp": 72,
        "xp_reward": 160,
        "enemy_type": "ice",
        "primary_element": "ice",
        "loot_table": [
            {"item": "ice_crystal", "chance": 0.6, "min": 1, "max": 2},
        ],
        "skills": [
            "water_bolt",
            "frost_shard",
            "weaken",
            "goblin_regroup",
        ],
        "basic_attack_skill": "basic_attack",
    }

    enemy_prototypes["briar_oracle"] = {
        "name": "Briar Oracle",
        "tier": "mid",
        "base_level": 31,
        "hp": 360,
        "attack": 24,
        "defense": 16,
        "agility": 13,
        "stamina": 32,
        "mp": 65,
        "xp_reward": 175,
        "enemy_type": "nature",
        "primary_element": "nature",
        "loot_table": [
            {"item": "briar_heart", "chance": 0.55, "min": 1, "max": 2},
        ],
        "skills": [
            "vine_whip",
            "armor_shatter",
            "rending_claw",
            "goblin_regroup",
        ],
        "basic_attack_skill": "basic_attack",
    }

    enemy_prototypes["dawn_sentinel"] = {
        "name": "Dawn Sentinel",
        "tier": "endgame",
        "base_level": 61,
        "hp": 560,
        "attack": 42,
        "defense": 26,
        "agility": 20,
        "stamina": 58,
        "mp": 88,
        "xp_reward": 410,
        "enemy_type": "light",
        "primary_element": "light",
        "loot_table": [
            {"item": "sun_shard", "chance": 0.65, "min": 1, "max": 2},
        ],
        "skills": [
            "radiant_lance",
            "lightning_arc",
            "water_bolt",
            "armor_shatter",
            "goblin_regroup",
        ],
        "basic_attack_skill": "basic_attack",
    }

    enemy_prototypes["fire_drake"] = {
        "name": "Fire Drake",
        "tier": "low",
        "base_level": 1,
        "hp": 260,
        "attack": 22,
        "defense": 10,
        "agility": 12,
        "stamina": 50,
        "mp": 50,
        "xp_reward": 150,
        "enemy_type": "fire",
        "primary_element": "fire",
        "is_boss": True,
        "shield_element": "fire",
        "shield_durability": 80,
        "loot_table": [
            {"item": "fire_scale", "chance": 0.85, "min": 2, "max": 3},
        ],
        "skills": [
            "fireball",
            "power_strike",
            "goblin_bash",
            "goblin_shot",
            "goblin_regroup",
            "weaken",
        ],
        "basic_attack_skill": "basic_attack",
    }

    enemy_prototypes["tide_sovereign"] = {
        "name": "Tide Sovereign",
        "tier": "mid",
        "base_level": 31,
        "hp": 1250,
        "attack": 44,
        "defense": 30,
        "agility": 19,
        "stamina": 90,
        "mp": 110,
        "xp_reward": 1100,
        "enemy_type": "water",
        "primary_element": "water",
        "is_boss": True,
        "shield_element": "water",
        "shield_durability": 360,
        "loot_table": [
            {"item": "tide_scale", "chance": 0.9, "min": 4, "max": 6},
        ],
        "skills": [
            "water_bolt",
            "fireball",
            "earth_spike",
            "lightning_arc",
            "goblin_bash",
            "armor_shatter",
            "goblin_regroup",
        ],
        "basic_attack_skill": "basic_attack",
    }

    enemy_prototypes["worldroot_titan"] = {
        "name": "Worldroot Titan",
        "tier": "endgame",
        "base_level": 61,
        "hp": 4200,
        "attack": 104,
        "defense": 64,
        "agility": 38,
        "stamina": 180,
        "mp": 210,
        "xp_reward": 5200,
        "enemy_type": "earth",
        "primary_element": "earth",
        "is_boss": True,
        "shield_element": "earth",
        "shield_durability": 1500,
        "loot_table": [
            {"item": "stone_core", "chance": 0.95, "min": 8, "max": 12},
            {"item": "storm_feather", "chance": 0.75, "min": 3, "max": 5},
        ],
        "skills": [
            "earth_spike",
            "wind_cutter",
            "lightning_arc",
            "fireball",
            "water_bolt",
            "power_strike",
            "goblin_bash",
            "rending_claw",
            "goblin_regroup",
        ],
        "basic_attack_skill": "basic_attack",
    }

    def resolve_skill(skill_name):

        if not skill_name:
            return None

        if skill_name in globals():
            return globals()[skill_name]

        return getattr(store, skill_name, None)


    def resolve_item(item_name):

        if not item_name:
            return None

        if item_name in globals():
            return globals()[item_name]

        return getattr(store, item_name, None)


    def resolve_enemy_level(data, requested_level=None):

        tier = data.get("tier", "low")
        minimum, maximum = enemy_tiers.get(
            tier,
            enemy_tiers["low"]
        )

        if requested_level is None:
            requested_level = getattr(
                store,
                "player_level",
                data.get("base_level", minimum)
            )

        return max(
            minimum,
            min(maximum, int(requested_level))
        )


    def scale_enemy_stat(stat_name, base_value, level_delta):

        growth = enemy_stat_growth.get(stat_name, 0.0)
        multiplier = max(0.1, 1.0 + growth * level_delta)
        scaled_value = int(round(base_value * multiplier))

        if base_value > 0:
            return max(1, scaled_value)

        return max(0, scaled_value)


    def spawn_enemy(prototype_key, level=None):

        data = enemy_prototypes.get(prototype_key)

        if data is None:
            return None

        tier = data.get("tier", "low")
        minimum, maximum = enemy_tiers.get(
            tier,
            enemy_tiers["low"]
        )
        base_level = max(
            minimum,
            min(maximum, int(data.get("base_level", minimum)))
        )
        enemy_level = resolve_enemy_level(data, level)
        level_delta = enemy_level - base_level

        scaled_stats = {
            stat_name: scale_enemy_stat(
                stat_name,
                data[stat_name],
                level_delta
            )
            for stat_name in enemy_stat_growth
            if stat_name in data
        }

        shield_durability = data.get("shield_durability")
        if shield_durability is not None:
            shield_durability = scale_enemy_stat(
                "shield_durability",
                shield_durability,
                level_delta
            )

        base_gold_reward = data.get(
            "gold_reward",
            max(1, data["xp_reward"] // 10)
        )
        gold_reward = scale_enemy_stat(
            "gold_reward",
            base_gold_reward,
            level_delta
        )

        resolved_skills = []

        for skill_name in data.get("skills", []):
            skill = resolve_skill(skill_name)
            if skill is not None:
                resolved_skills.append(skill)

        resolved_loot = []
        for drop in data.get("loot_table", []):
            item = resolve_item(drop.get("item"))
            if item is not None:
                resolved_loot.append({
                    "item": item,
                    "chance": drop.get("chance", 1.0),
                    "min": drop.get("min", 1),
                    "max": drop.get("max", 1),
                })

        basic_attack_skill = resolve_skill(
            data.get(
                "basic_attack_skill",
                "basic_attack"
            )
        )

        return Enemy(
            name=data["name"],
            hp=scaled_stats["hp"],
            attack=scaled_stats["attack"],
            defense=scaled_stats["defense"],
            agility=scaled_stats["agility"],
            stamina=scaled_stats["stamina"],
            mp=scaled_stats["mp"],
            xp_reward=scaled_stats["xp_reward"],
            enemy_type=data["enemy_type"],
            skills=resolved_skills,
            basic_attack_skill=basic_attack_skill,
            is_boss=data.get("is_boss", False),
            primary_element=data.get("primary_element"),
            elemental_multipliers=data.get(
                "elemental_multipliers",
                {}
            ),
            shield_element=data.get("shield_element"),
            shield_durability=shield_durability,
            level=enemy_level,
            tier=tier,
            loot_table=resolved_loot,
            gold_reward=gold_reward,
        )

    def spawn_enemies(list_of_keys, level=None):
        """Spawn a group at the requested level or the player's current level."""
        enemies = []
        for key in list_of_keys:
            e = spawn_enemy(key, level=level)
            if e is not None:
                enemies.append(e)
        return enemies


    def spawn_region_enemies(region_key, list_of_keys, level=None):
        """Spawn only tiers available in a region at its progression level."""
        region_bands = enemy_region_bands.get(region_key)
        if region_bands is None:
            return []

        requested_level = level
        if requested_level is None:
            requested_level = getattr(store, "player_level", 1)
        requested_level = int(requested_level)

        enemies = []
        for key in list_of_keys:
            data = enemy_prototypes.get(key)
            if data is None:
                continue

            tier = data.get("tier", "low")
            level_band = region_bands.get(tier)
            if level_band is None:
                continue

            minimum, maximum = level_band
            enemy_level = max(
                minimum,
                min(maximum, requested_level)
            )
            enemy = spawn_enemy(key, level=enemy_level)
            if enemy is not None:
                enemies.append(enemy)

        return enemies