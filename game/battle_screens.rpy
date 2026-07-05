screen battle_screen():

    frame:
        xalign 0.5
        yalign 0.05

        vbox:

            text "Enemies"

            for idx, enemy in enumerate(store.current_enemies):
                if enemy.hp > 0:
                    hbox:
                        spacing 12
                        text "[enemy.name]"
                        bar:
                            value enemy.hp
                            range enemy.max_hp
                            xmaximum 300
                        text "[enemy.hp]/[enemy.max_hp]"
                        textbutton "Target":
                            action Function(select_enemy_by_index, idx)

    frame:
        xalign 0.05
        yalign 0.8

        vbox:

            text "HP"
            bar:
                value player_hp
                range player_max_hp
                xmaximum 500

            text "[player_hp]/[player_max_hp]"


            text "MP"
            bar:
                value player_mp
                range player_max_mp
                xmaximum 500

            text "[player_mp]/[player_max_mp]"


            text "Stamina"
            bar:
                value player_stamina
                range player_max_stamina
                xmaximum 500

            text "[player_stamina]/[player_max_stamina]"

    frame:

        xalign 0.5
        yalign 0.6

        xsize 800
        ysize 200

        viewport:

            mousewheel True

            draggable True

            scrollbars "vertical"

            vbox:

                spacing 4

                for msg in battle_messages:

                    text msg

    frame:
        xalign 0.5
        yalign 0.9

        hbox:

            spacing 20

            textbutton "Attack":
                action Function(player_attack_action)
                sensitive is_player_turn()

            textbutton "Defend":
                action Function(defend_action)
                sensitive is_player_turn()

            textbutton "Power Strike":

                action Function(player_skill_action,power_strike)
                sensitive (is_player_turn())