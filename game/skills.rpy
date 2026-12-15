init python:

    class Skill:

        def __init__(
            self,
            name,
            power=1.0,
            cost=0,
            resource_type="stamina",
            description="",
            element="physical",
            ai_weight=1,
            resource_recovery=0,
            is_basic_attack=False,
            status_effect=None,
            status_duration=0,
            status_magnitude=0.0,
            cooldown=0,
            unlock_level=1
        ):

            self.name = name

            self.power = power

            self.cost = cost

            self.resource_type = (
                resource_type
            )

            self.description = (
                description
            )

            self.element = element

            self.ai_weight = ai_weight

            self.resource_recovery = (
                resource_recovery
            )

            self.is_basic_attack = (
                is_basic_attack
            )

            self.status_effect = status_effect
            self.status_duration = status_duration
            self.status_magnitude = status_magnitude
            self.cooldown = max(0, cooldown)
            self.unlock_level = max(1, unlock_level)


    basic_attack = Skill(
        name="Basic Attack",
        power=1.0,
        cost=0,
        resource_type="stamina",
        description="A basic attack.",
        element="physical",
        ai_weight=4,
        resource_recovery=0,
        is_basic_attack=True
    )

    power_strike = Skill(

        name="Power Strike",
        power=1.5,
        cost=10,
        resource_type="stamina",
        description="A powerful physical strike.",
        element="physical",
        ai_weight=2
    )

    fireball = Skill(
        name="Fireball",
        power=2.0,
        cost=8,
        resource_type="mp",
        description="A powerful magic attack.",
        element="fire",
        ai_weight=2,
        cooldown=1
    )

    water_bolt = Skill(
        name="Water Bolt",
        power=1.8,
        cost=7,
        resource_type="mp",
        description="A focused Water-element attack.",
        element="water",
        ai_weight=3,
        cooldown=1,
        unlock_level=2
    )

    earth_spike = Skill(
        name="Earth Spike",
        power=1.9,
        cost=8,
        resource_type="mp",
        description="A focused Earth-element attack.",
        element="earth",
        ai_weight=2,
        cooldown=1,
        unlock_level=4
    )

    wind_cutter = Skill(
        name="Wind Cutter",
        power=1.65,
        cost=7,
        resource_type="stamina",
        description="A fast Wind-element slash.",
        element="wind",
        ai_weight=3,
        unlock_level=3
    )

    lightning_arc = Skill(
        name="Lightning Arc",
        power=2.0,
        cost=10,
        resource_type="mp",
        description="A powerful Lightning-element attack.",
        element="lightning",
        ai_weight=2,
        cooldown=2,
        unlock_level=6
    )

    frost_shard = Skill(
        name="Frost Shard",
        power=1.85,
        cost=8,
        resource_type="mp",
        description="A sharp Ice-element projectile.",
        element="ice",
        ai_weight=2,
        cooldown=1,
        unlock_level=9
    )

    vine_whip = Skill(
        name="Vine Whip",
        power=1.7,
        cost=7,
        resource_type="mp",
        description="A lash of thorned Nature magic.",
        element="nature",
        ai_weight=3,
        unlock_level=10
    )

    radiant_lance = Skill(
        name="Radiant Lance",
        power=1.95,
        cost=9,
        resource_type="mp",
        description="A focused Light-element strike.",
        element="light",
        ai_weight=2,
        cooldown=1,
        unlock_level=11
    )

    armor_shatter = Skill(
        name="Armor Shatter",
        power=0.7,
        cost=7,
        resource_type="mp",
        description="Deals light damage and reduces defense for two turns.",
        element="earth",
        ai_weight=3,
        status_effect="defense_down",
        status_duration=2,
        status_magnitude=0.3,
        cooldown=2,
        unlock_level=7
    )

    rending_claw = Skill(
        name="Rending Claw",
        power=1.1,
        cost=9,
        resource_type="stamina",
        description="A tearing strike that causes Bleed for three turns.",
        element="physical",
        ai_weight=3,
        status_effect="bleed",
        status_duration=3,
        status_magnitude=0.04,
        cooldown=1,
        unlock_level=8
    )

    goblin_bash = Skill(
        name="Bash",
        power=1.2,
        cost=6,
        resource_type="stamina",
        description="A heavy bash.",
        element="physical",
        ai_weight=2
    )

    goblin_shot = Skill(
        name="Shoot",
        power=1.1,
        cost=5,
        resource_type="stamina",
        description="A precise ranged shot.",
        element="physical",
        ai_weight=2
    )

    goblin_regroup = Skill(
        name="Regroup",
        power=0.0,
        cost=4,
        resource_type="mp",
        description="A brief reset to recover focus.",
        element="physical",
        ai_weight=1,
        resource_recovery=8
    )

    weaken = Skill(
        name="Weaken",
        power=0.5,
        cost=5,
        resource_type="mp",
        description="Deals light damage and reduces attack for two turns.",
        element="dark",
        ai_weight=3,
        status_effect="attack_down",
        status_duration=2,
        status_magnitude=0.25,
        cooldown=1,
        unlock_level=5
    )

    elemental_opposites = {
        "fire": "water",
        "water": "fire",
        "earth": "wind",
        "wind": "earth",
    }

    player_skill_catalog = [
        power_strike,
        fireball,
        water_bolt,
        wind_cutter,
        earth_spike,
        weaken,
        lightning_arc,
        armor_shatter,
        rending_claw,
        frost_shard,
        vine_whip,
        radiant_lance,
    ]


