style battle_frame is frame
style battle_vbox is vbox
style battle_hbox is hbox
style battle_viewport is viewport
style battle_bar is bar
style battle_text is gui_text:
    size 32
    color "#edf1f4"

style battle_button is button:
    xpadding 8
    ypadding 4

style battle_button_text is button_text:
    size 32
    xalign 0.5
    color "#edf1f4"
    hover_color "#ffffff"
    insensitive_color "#87919a"


screen battle_screen():

    style_prefix "battle"

    add "village"

    $ selected_target = get_selected_enemy() or get_primary_enemy()

    frame:
        xalign 0.025
        yalign 0.025
        xsize 420
        background Solid("#101820dd")
        padding (18, 14)

        vbox:
            spacing 7
            text "PARTY" size 40
            text "Strategist  Lv. [player_level]"
            bar value player_hp range player_max_hp xsize 370 ysize 18
            text "HP [player_hp]/[player_max_hp]     MP [player_mp]/[player_max_mp]"
            text "Stamina [player_stamina]/[player_max_stamina]"

            for companion in active_companions:
                hbox:
                    spacing 10
                    text "[companion.name]"
                    if companion.hp <= 0:
                        text "DOWN"
                    else:
                        text "[companion.hp]/[companion.max_hp] HP"
                bar value companion.hp range companion.max_hp xsize 370 ysize 14
                if companion.status_effects:
                    for effect_name, effect in companion.status_effects.items():
                        text "[effect_name] ([effect['duration']])"

            if player_status_effects:
                for effect_name, effect in player_status_effects.items():
                    text "[effect_name] ([effect['duration']])"

    if selected_target:
        frame:
            xalign 0.975
            yalign 0.025
            xsize 420
            background Solid("#101820dd")
            padding (18, 14)

            vbox:
                spacing 7
                text "TARGET" size 23
                text "[selected_target.name]  Lv. [selected_target.level]"
                bar value selected_target.hp range selected_target.max_hp xsize 370 ysize 18
                text "HP [selected_target.hp]/[selected_target.max_hp]"
                text "Element: [selected_target.primary_element]"
                if selected_target.is_boss:
                    text "[selected_target.shield_element] Shield [selected_target.shield_durability]/[selected_target.max_shield_durability]"
                if selected_target.status_effects:
                    for effect_name, effect in selected_target.status_effects.items():
                        text "[effect_name] ([effect['duration']])"

    frame:
        xalign 0.5
        yalign 1.0
        xsize 1920
        ysize 390
        background Solid("#10161eeF")
        padding (14, 12)

        hbox:
            xalign 0.5
            spacing 12

            frame:
                xsize 380
                ysize 350
                background Solid("#1b2630ee")
                padding (10, 8)

                vbox:
                    spacing 6
                    text "COMMANDS" size 23

                    if battle_action_mode == "attack":
                        vpgrid:
                            cols 3
                            spacing 5
                            xsize 350
                            ysize 292
                            draggable True
                            mousewheel True
                            scrollbars "vertical"

                            for skill in get_player_skills():
                                textbutton "[skill.name]\n[skill.cost] [skill.resource_type][player_skill_cooldown_label(skill)]":
                                    xsize 108
                                    ysize 78
                                    action Function(player_skill_action, skill)
                                    sensitive is_player_turn() and can_use_player_skill(skill)

                    elif battle_action_mode == "inventory":
                        viewport:
                            xsize 350
                            ysize 260
                            mousewheel True
                            draggable True
                            scrollbars "vertical"
                            vbox:
                                spacing 5
                                if inventory:
                                    for item in inventory:
                                        textbutton "[item.name]":
                                            xfill True
                                            action Function(player_item_action, item)
                                            sensitive is_player_turn()
                                else:
                                    text "No items"

                    elif battle_action_mode == "talk":
                        vbox:
                            spacing 5
                            textbutton "Threaten":
                                xfill True
                                action Function(player_talk_action, "threaten")
                                sensitive is_player_turn()
                            textbutton "Taunt":
                                xfill True
                                action Function(player_talk_action, "taunt")
                                sensitive is_player_turn()
                            textbutton "Reason":
                                xfill True
                                action Function(player_talk_action, "reason")
                                sensitive is_player_turn()

                    elif battle_action_mode == "flee":
                        vbox:
                            spacing 5
                            textbutton "Flee":
                                xfill True
                                action Function(player_flee_action)
                                sensitive is_player_turn()
                            textbutton "Surrender":
                                xfill True
                                action Function(player_surrender_action)
                                sensitive is_player_turn()

                    else:
                        text "Choose an action."

                    if battle_action_mode not in ("main", "act"):
                        textbutton "Back":
                            xfill True
                            action Function(reset_battle_action_menu)

            frame:
                xsize 670
                ysize 350
                background Solid("#1b2630ee")
                padding (10, 8)

                vbox:
                    spacing 6
                    text "BATTLE LOG" size 23
                    viewport id "battle_log_viewport":
                        xsize 640
                        ysize 300
                        mousewheel True
                        draggable True
                        scrollbars "vertical"
                        vbox:
                            spacing 4
                            for msg in battle_messages:
                                text msg

            frame:
                xsize 175
                ysize 350
                background Solid("#1b2630ee")
                padding (9, 8)

                vbox:
                    spacing 7
                    textbutton "Attack":
                        xfill True
                        action Function(set_battle_action_mode, "attack")
                        sensitive is_player_turn()
                    textbutton "Defend":
                        xfill True
                        action Function(defend_action)
                        sensitive is_player_turn()
                    textbutton "Heal":
                        xfill True
                        action Function(player_heal_action)
                        sensitive is_player_turn()
                    textbutton "Support":
                        xfill True
                        action Function(player_support_action)
                        sensitive is_player_turn()
                    textbutton "Items":
                        xfill True
                        action Function(set_battle_action_mode, "inventory")
                        sensitive is_player_turn()
                    textbutton "Talk":
                        xfill True
                        action Function(set_battle_action_mode, "talk")
                        sensitive is_player_turn()
                    textbutton "Escape":
                        xfill True
                        action Function(set_battle_action_mode, "flee")
                        sensitive is_player_turn()

            frame:
                xsize 500
                ysize 350
                background Solid("#1b2630ee")
                padding (10, 8)

                vbox:
                    spacing 5
                    text "ENEMY PARTY" size 23

                    viewport:
                        xsize 475
                        ysize 300
                        mousewheel True
                        draggable True
                        scrollbars "vertical"
                        vbox:
                            spacing 4
                            for idx, enemy in enumerate(current_enemies):
                                if enemy.hp > 0:
                                    textbutton "[enemy.name]  Lv.[enemy.level]  [enemy.hp]/[enemy.max_hp] HP":
                                        xfill True
                                        action Function(select_enemy_by_index, idx)
                                        selected enemy is selected_target

                                    if enemy.is_boss:
                                        text "[enemy.shield_element] shield [enemy.shield_durability]/[enemy.max_shield_durability]"

    if battle_menu_message:
        text battle_menu_message:
            xalign 0.5
            yalign 0.59