default current_menu_tab = "character"

screen menu_screen():

    modal True

    frame:

        xalign 0.5
        yalign 0.5

        xsize 1400
        ysize 900

        vbox:

            spacing 20

            hbox:

                spacing 20
                xalign 0.5

                textbutton "Character":
                    action SetVariable(
                        "current_menu_tab",
                        "character"
                    )

                textbutton "Inventory":
                    action SetVariable(
                        "current_menu_tab",
                        "inventory"
                    )

                textbutton "Equipment":
                    action SetVariable(
                        "current_menu_tab",
                        "equipment"
                    )

                textbutton "Crafting":
                    action SetVariable(
                        "current_menu_tab",
                        "crafting"
                    )

                textbutton "Shop":
                    action SetVariable(
                        "current_menu_tab",
                        "shop"
                    )
                    sensitive not battle_active

                textbutton "Quests":
                    action SetVariable(
                        "current_menu_tab",
                        "quests"
                    )

            add Solid("#666")
            xsize 1200
            ysize 2

            if current_menu_tab == "character":

                use character_tab

            elif current_menu_tab == "inventory":

                use inventory_tab

            elif current_menu_tab == "equipment":

                use equipment_tab

            elif current_menu_tab == "crafting":

                use crafting_tab

            elif current_menu_tab == "shop":

                use shop_tab

            elif current_menu_tab == "quests":

                use quest_tab

            null height 20

            textbutton "Close":
                xalign 0.5
                action Hide("menu_screen")


screen menu_keybind():
    key "K_c" action Show("menu_screen")


screen crafting_tab():

    vbox:
        spacing 16
        xalign 0.5

        text "Crafting" size 40 xalign 0.5

        for recipe in crafting_recipes:
            frame:
                xsize 1000

                vbox:
                    spacing 6
                    text "[recipe['name']]"
                    text "Creates: [recipe['output_name']]"

                    for material_name, quantity in recipe["ingredients"]:
                        text "[material_name]: [get_item_count(material_name)] / [quantity]"

                    textbutton "Craft [recipe['output_name']]":
                        action Function(craft_item, recipe)
                        sensitive can_craft(recipe)

        if crafting_message:
            text "[crafting_message]"


screen shop_tab():

    vbox:
        spacing 16
        xalign 0.5

        text "Shop" size 40 xalign 0.5
        text "Gold: [player_gold]"

        for entry in shop_catalog:
            hbox:
                spacing 20
                text "[entry['name']] ([entry['price']] Gold)"
                textbutton "Buy":
                    action Function(purchase_shop_item, entry)
                    sensitive player_gold >= entry["price"] and not battle_active

        if shop_message:
            text "[shop_message]"