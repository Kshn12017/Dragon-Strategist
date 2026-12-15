screen battle_screen():

    frame:
        xalign 0.5
        yalign 0.05

        vbox:

            text "Enemies"

            for idx, enemy in enumerate(store.current_enemies):
                if enemy.hp > 0:
                    vbox:
                        spacing 4
                        hbox:
                            spacing 12
                            text "[enemy.name] Lv. [enemy.level] ([enemy.tier])"
                            bar:
                                value enemy.hp
                                range enemy.max_hp
                                xmaximum 300
                            text "[enemy.hp]/[enemy.max_hp]"
                            textbutton "Target":
                                action Function(select_enemy_by_index, idx)
                        if enemy.skills:
                            text "Skills: [', '.join(skill.name for skill in enemy.skills)]"
                        else:
                            text "Skills: none"
                        text "Element: [enemy.primary_element]"
                        if enemy.status_effects:
                            for effect_name, effect in enemy.status_effects.items():
                                text "Status: [effect_name] ([effect['duration']] turns)"
                        if enemy.is_boss:
                            text "[enemy.shield_element] Shield: [enemy.shield_durability]/[enemy.max_shield_durability]"
                        text "HP [enemy.hp] | MP [enemy.mp] | Stamina [enemy.stamina]"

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

            if player_status_effects:
                for effect_name, effect in player_status_effects.items():
                    text "Status: [effect_name] ([effect['duration']] turns)"

    if active_companions:
        frame:
            xalign 0.05
            yalign 0.4
            xsize 460

            vbox:
                spacing 8
                text "Companions"

                for companion in active_companions:
                    vbox:
                        spacing 3
                        text "[companion.name]"
                        bar:
                            value companion.hp
                            range companion.max_hp
                            xmaximum 320
                        text "HP [companion.hp]/[companion.max_hp]"

                        if companion.hp <= 0:
                            text "Down"
                        elif companion.status_effects:
                            for effect_name, effect in companion.status_effects.items():
                                text "Status: [effect_name] ([effect['duration']] turns)"

    frame:

        xalign 0.95
        yalign 0.5

        xsize 520
        ysize 500

        viewport id "battle_log_viewport":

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

        vbox:

            spacing 8

            if battle_action_mode == "main":

                hbox:
                    spacing 12
                    textbutton "Act":
                        action Function(set_battle_action_mode, "act")
                        sensitive is_player_turn()
                    textbutton "Inventory":
                        action Function(set_battle_action_mode, "inventory")
                        sensitive is_player_turn()
                    textbutton "Talk":
                        action Function(set_battle_action_mode, "talk")
                        sensitive is_player_turn()
                    textbutton "Flee/Surrender":
                        action Function(set_battle_action_mode, "flee")
                        sensitive is_player_turn()

            elif battle_action_mode == "act":

                hbox:
                    spacing 12
                    textbutton "Attack":
                        action Function(set_battle_action_mode, "attack")
                        sensitive is_player_turn()
                    textbutton "Defend":
                        action Function(defend_action)
                        sensitive is_player_turn()
                    textbutton "Heal":
                        action Function(player_heal_action)
                        sensitive is_player_turn()
                    textbutton "Support":
                        action Function(player_support_action)
                        sensitive is_player_turn()
                textbutton "Back":
                    action Function(reset_battle_action_menu)

            elif battle_action_mode == "attack":

                vbox:
                    spacing 6
                    text "Choose a skill:"
                    viewport:
                        xsize 420
                        ysize 300
                        mousewheel True
                        draggable True
                        scrollbars "vertical"

                        vbox:
                            spacing 4
                            for skill in get_player_skills():
                                textbutton "[skill.name] ([skill.cost] [skill.resource_type])[player_skill_cooldown_label(skill)]":
                                    action Function(player_skill_action, skill)
                                    sensitive is_player_turn() and can_use_player_skill(skill)
                    textbutton "Back":
                        action Function(set_battle_action_mode, "act")

            elif battle_action_mode == "inventory":

                hbox:
                    spacing 12
                    if len(inventory) > 0:
                        for item in inventory:
                            textbutton "[item.name]":
                                action Function(player_item_action, item)
                                sensitive is_player_turn()
                    else:
                        text "No items"
                textbutton "Back":
                    action Function(reset_battle_action_menu)

            elif battle_action_mode == "talk":

                hbox:
                    spacing 12
                    textbutton "Threaten":
                        action Function(player_talk_action, "threaten")
                        sensitive is_player_turn()
                    textbutton "Taunt":
                        action Function(player_talk_action, "taunt")
                        sensitive is_player_turn()
                    textbutton "Reason":
                        action Function(player_talk_action, "reason")
                        sensitive is_player_turn()
                textbutton "Back":
                    action Function(reset_battle_action_menu)

            elif battle_action_mode == "flee":

                hbox:
                    spacing 12
                    textbutton "Flee":
                        action Function(player_flee_action)
                        sensitive is_player_turn()
                    textbutton "Surrender":
                        action Function(player_surrender_action)
                        sensitive is_player_turn()
                textbutton "Back":
                    action Function(reset_battle_action_menu)

            if battle_menu_message:
                text "[battle_menu_message]"