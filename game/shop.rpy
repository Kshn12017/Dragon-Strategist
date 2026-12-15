default player_gold = 100
default shop_message = ""

init python:

    shop_catalog = [
        {
            "item_key": "health_potion",
            "name": "Health Potion",
            "price": 25,
        },
        {
            "item_key": "basic_sword",
            "name": "Basic Sword",
            "price": 80,
        },
        {
            "item_key": "leather_armor",
            "name": "Leather Armor",
            "price": 65,
        },
        {
            "item_key": "guardian_charm",
            "name": "Guardian Charm",
            "price": 100,
        },
    ]


    def purchase_shop_item(entry):

        global player_gold
        global shop_message

        if battle_active:
            shop_message = "Shopping is unavailable during combat."
            return False

        if entry not in shop_catalog:
            shop_message = "That item is not available."
            return False

        item = getattr(store, entry["item_key"], None)
        if item is None:
            shop_message = "That item is unavailable."
            return False

        price = max(0, int(entry["price"]))
        if player_gold < price:
            shop_message = "Not enough Gold."
            return False

        player_gold -= price
        add_item(item)
        shop_message = f"Bought {item.name}."
        return True


    def award_gold(amount):

        global player_gold
        player_gold += max(0, int(amount))