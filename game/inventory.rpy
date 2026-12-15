default inventory = []
default selected_inventory_item = None

init python:

    def add_item(item):

        inventory.append(item)

    def remove_item(item):

        if item in inventory:
            inventory.remove(item)

    def has_item(item):

        return item in inventory


    def consume_health_potion(item):

        if (
            not has_item(item)
            or not isinstance(item, Consumable)
            or item.name != "Health Potion"
        ):
            return None

        recovered = heal_player(get_potion_heal_amount())
        if recovered <= 0:
            return 0

        remove_item(item)
        return recovered


    def use_consumable(item):

        if store.battle_active:
            return False

        recovered = consume_health_potion(item)
        if recovered is None:
            renpy.notify("That consumable has no use effect yet.")
            return False

        if recovered == 0:
            renpy.notify("HP is already full.")
            return False

        renpy.notify(f"Health Potion restored {recovered} HP.")
        return True