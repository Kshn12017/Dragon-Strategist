# ==================================================
# ITEM CLASSIFICATION
# ==================================================

init python:

    class Item:

        def __init__(self, name):

            self.name = name


    class Equipment(Item):

        def __init__(self, name):

            super().__init__(name)


    class Weapon(Equipment):

        def __init__(
            self,
            name,
            strength=0,
            intelligence=0
        ):

            super().__init__(name)

            self.strength = strength
            self.intelligence = intelligence


    class Armor(Equipment):

        def __init__(self, name, defense=0, resistance=0):

            super().__init__(name)
            self.defense = defense
            self.resistance = resistance


    class Accessory(Equipment):

        def __init__(
            self,
            name,
            defense=0,
            resistance=0,
            luck=0
        ):

            super().__init__(name)
            self.defense = defense
            self.resistance = resistance
            self.luck = luck

    class Consumable(Item):

        def __init__(
            self,
            name,
            description=""
        ):

            super().__init__(name)

            self.description = description


    class Material(Item):

        def __init__(
            self,
            name,
            description=""
        ):

            super().__init__(name)

            self.description = description


    class QuestItem(Item):

        def __init__(
            self,
            name,
            description=""
        ):

            super().__init__(name)

            self.description = description

# ==================================================
# ITEMS AND EQUIPMENTS
# ==================================================

    basic_sword = Weapon(
        name="Basic Sword",
        strength=5
    )

    basic_staff = Weapon(
        name="Basic Staff",
        intelligence=5
    )

    leather_armor = Armor(
        name="Leather Armor",
        defense=3
    )

    guardian_charm = Accessory(
        name="Guardian Charm",
        defense=1,
        resistance=5,
        luck=1
    )

    warden_armor = Armor(
        name="Warden Armor",
        defense=6,
        resistance=2
    )

    stormwrought_charm = Accessory(
        name="Stormwrought Charm",
        defense=1,
        resistance=3,
        luck=3
    )

    health_potion = Consumable(
        name="Health Potion",
        description="Restores health."
    )

    goblin_fang = Material(
        name="Goblin Fang",
        description="A crafting material."
    )

    tide_scale = Material(
        name="Tide Scale",
        description="A water-aligned crafting material."
    )

    stone_core = Material(
        name="Stone Core",
        description="A dense earth-aligned crafting material."
    )

    storm_feather = Material(
        name="Storm Feather",
        description="A lightning-charged crafting material."
    )

    fire_scale = Material(
        name="Fire Scale",
        description="A heat-resistant crafting material."
    )

    ice_crystal = Material(
        name="Ice Crystal",
        description="A cold, water-rich crafting material."
    )

    briar_heart = Material(
        name="Briar Heart",
        description="A living core used in nature-aligned crafting."
    )

    sun_shard = Material(
        name="Sun Shard",
        description="A fragment that holds concentrated light."
    )


# ==================================================
# EQUIPMENT HELPER FUNCTIONS
# ==================================================

    def equip_weapon(weapon):

        store.equipment_slots["weapon"] = weapon

    def unequip_weapon():

        store.equipment_slots["weapon"] = None

    def equip_armor(armor):

        if isinstance(armor, Armor):
            store.equipment_slots["armor"] = armor

    def unequip_armor():

        store.equipment_slots["armor"] = None

    def equip_accessory(accessory):

        if isinstance(accessory, Accessory):
            store.equipment_slots["accessory"] = accessory

    def unequip_accessory():

        store.equipment_slots["accessory"] = None