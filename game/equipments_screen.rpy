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

        $ armor = equipment_slots["armor"]

        if armor:

            text "Armor: [armor.name]"
            text "Defense +[armor.defense] | Resistance +[armor.resistance]"
            textbutton "Unequip Armor":
                action Function(unequip_armor)

        else:

            text "Armor: Empty"

        $ accessory = equipment_slots["accessory"]

        if accessory:

            text "Accessory: [accessory.name]"
            text "Defense +[accessory.defense] | Resistance +[accessory.resistance] | Luck +[accessory.luck]"
            textbutton "Unequip Accessory":
                action Function(unequip_accessory)

        else:

            text "Accessory: Empty"