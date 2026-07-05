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

    health_potion = Consumable(
        name="Health Potion",
        description="Restores health."
    )

    goblin_fang = Material(
        name="Goblin Fang",
        description="A crafting material."
    )


# ==================================================
# EQUIPMENT HELPER FUNCTIONS
# ==================================================

    def equip_weapon(weapon):

        store.equipment_slots["weapon"] = weapon

    def unequip_weapon():

        store.equipment_slots["weapon"] = None