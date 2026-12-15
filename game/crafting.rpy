default crafting_message = ""

init python:

    crafting_recipes = [
        {
            "name": "Warden Armor",
            "ingredients": [
                ("Stone Core", 2),
                ("Goblin Fang", 1),
            ],
            "output": "warden_armor",
            "output_name": "Warden Armor",
        },
        {
            "name": "Stormwrought Charm",
            "ingredients": [
                ("Storm Feather", 2),
                ("Briar Heart", 1),
            ],
            "output": "stormwrought_charm",
            "output_name": "Stormwrought Charm",
        },
    ]


    def get_item_count(item_name):

        return sum(
            1 for owned_item in store.inventory
            if owned_item.name == item_name
        )


    def can_craft(recipe):

        return all(
            get_item_count(material) >= quantity
            for material, quantity in recipe["ingredients"]
        )


    def craft_item(recipe):

        global crafting_message

        if recipe not in crafting_recipes or not can_craft(recipe):
            crafting_message = "Not enough materials."
            return False

        output = getattr(store, recipe["output"], None)
        if output is None:
            crafting_message = "Crafting output is unavailable."
            return False

        for material_name, quantity in recipe["ingredients"]:
            for _ in range(quantity):
                material = next(
                    item for item in store.inventory
                    if item.name == material_name
                )
                remove_item(material)

        add_item(output)
        crafting_message = f"Crafted {recipe['output_name']}."
        return True