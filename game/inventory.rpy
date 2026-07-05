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