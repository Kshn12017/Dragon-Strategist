screen equipment_tab():

    vbox:

        spacing 30
        xalign 0.5

        text "Equipment" size 40 xalign 0.5

        $ weapon = equipment_slots["weapon"]

        if weapon:

            text "Weapon: [weapon.name]"

            textbutton "Unequip":

                action Function(unequip_weapon)

        else:

            text "Weapon: Empty"

        if equipment_slots["armor"]:

            text "Armor: [equipment_slots['armor'].name]"

        else:

            text "Armor: Empty"

        if equipment_slots["accessory"]:

            text "Accessory: [equipment_slots['accessory'].name]"

        else:

            text "Accessory: Empty"