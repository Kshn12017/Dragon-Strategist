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

            elif current_menu_tab == "quests":

                use quest_tab

            null height 20

            textbutton "Close":
                xalign 0.5
                action Hide("menu_screen")


screen menu_keybind():
    key "K_c" action Show("menu_screen")