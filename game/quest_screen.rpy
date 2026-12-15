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
                            if objective in getattr(quest, "completed_objectives", []):
                                text "[x] [objective]"
                            else:
                                text "[ ] [objective]"

        if completed_quests:
            text "Completed"
            for quest in completed_quests:
                text "[quest.title]"