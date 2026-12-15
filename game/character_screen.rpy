screen character_tab():

    vbox:
        xsize 1400
        spacing 20
        xalign 0.5

        null height 20

        text "Character Sheet" size 40 xalign 0.5

        hbox:
            xalign 0.5
            spacing 150

            vbox:
                text "Level: [player_level]"
                text "Experience: [player_exp]"
                text "Gold: [player_gold]"
                text "Available Stat Points: [player_stat_points]"

            vbox:
                text "HP: [player_hp]/[player_max_hp]"
                text "MP: [player_mp]/[player_max_mp]"
                text "Stamina: [player_stamina]/[player_max_stamina]"

        null height 10

        # Separator line
        add Solid("#666") xsize 800 ysize 2 xalign 0.5

        hbox:
            xalign 0.5
            spacing 150

            vbox:

                hbox:
                    spacing 10

                    text "Strength: [strength]":
                        yalign 0.5

                    if player_stat_points > 0:
                        textbutton "+":
                            action Function(increase_stat, "strength")

                hbox:
                    spacing 10

                    text "Defense: [defense]":
                        yalign 0.5

                    if player_stat_points > 0:
                        textbutton "+":
                            action Function(increase_stat, "defense")

                hbox:
                    spacing 10

                    text "Constitution: [constitution]":
                        yalign 0.5

                    if player_stat_points > 0:
                        textbutton "+":
                            action Function(increase_stat, "constitution")
                            

                hbox:
                    spacing 10

                    text "Agility: [agility]":
                        yalign 0.5

                    if player_stat_points > 0:
                        textbutton "+":
                            action Function(increase_stat, "agility")

                hbox:
                    spacing 10

                    text "Dexterity: [dexterity]":
                        yalign 0.5

                    if player_stat_points > 0:
                        textbutton "+":
                            action Function(increase_stat, "dexterity")

            vbox:

                hbox:
                    spacing 10

                    text "Intelligence: [intelligence]":
                        yalign 0.5

                    if player_stat_points > 0:
                        textbutton "+":
                            action Function(increase_stat, "intelligence")

                hbox:
                    spacing 10

                    text "Wisdom: [wisdom]":
                        yalign 0.5

                    if player_stat_points > 0:
                        textbutton "+":
                            action Function(increase_stat, "wisdom")

                hbox:
                    spacing 10

                    text "Resistance: [resistance]":
                        yalign 0.5

                    if player_stat_points > 0:
                        textbutton "+":
                            action Function(increase_stat, "resistance")


                hbox:
                    spacing 10

                    text "Luck: [luck]":
                        yalign 0.5

                    if player_stat_points > 0:
                        textbutton "+":
                            action Function(increase_stat, "luck")

                hbox:
                    spacing 10

                    text "Charisma: [charisma]":
                        yalign 0.5

                    if player_stat_points > 0:
                        textbutton "+":
                            action Function(increase_stat, "charisma")