screen quest_tab():

    vbox:

        spacing 20

        text "Quest Log" size 40

        if len(active_quests) == 0:

            text "No Active Quests"

        else:

            for quest in active_quests:

                frame:

                    vbox:

                        spacing 5

                        text "[quest.title]"

                        text "[quest.description]"

                        for objective in quest.objectives:

                            text "- [objective]"