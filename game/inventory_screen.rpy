screen inventory_tab():

    if (
        selected_inventory_item is None
        and len(inventory) > 0
    ):

        $ selected_inventory_item = inventory[0]

    viewport:

        xalign 0.5
        yalign 0.5

        xsize 1200
        ysize 700

        vbox:

            spacing 20

            text "Inventory" size 40 xalign 0.5

            vbox:

                spacing 10

                hbox:

                    spacing 50

                    vbox:

                        spacing 10

                        if len(inventory) == 0:

                            text "Inventory Empty"

                        else:

                            for item in inventory:

                                textbutton item.name:
                                    action SetVariable(
                                        "selected_inventory_item",
                                        item
                                    )

                    frame:

                        xsize 500

                        if selected_inventory_item:

                            vbox:

                                spacing 10

                                text "[selected_inventory_item.name]"
                            
                                if isinstance(
                                    selected_inventory_item,
                                    Weapon
                                ):

                                    text "Type: Weapon"

                                    text "Strength Bonus: +[selected_inventory_item.strength]"

                                    text "Intelligence Bonus: +[selected_inventory_item.intelligence]"

                                    textbutton "Equip":

                                        action Function(
                                            equip_weapon,
                                            selected_inventory_item
                                        )


                                elif isinstance(
                                    selected_inventory_item,
                                    Consumable
                                ):

                                    text "Type: Consumable"

                                    text "[selected_inventory_item.description]"

                                elif isinstance(
                                    selected_inventory_item,
                                    Material
                                ):

                                    text "Type: Material"

                                    text "[selected_inventory_item.description]"

                                elif isinstance(
                                    selected_inventory_item,
                                    QuestItem
                                ):

                                    text "Type: Quest Item"

                                    text "[selected_inventory_item.description]"

