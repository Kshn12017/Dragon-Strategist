default active_quests = []
default completed_quests = []

init python:

    class Quest:

        def __init__(
            self,
            quest_id,
            title,
            description,
            objectives=None,
            rewards=None
        ):

            self.quest_id = quest_id

            self.title = title

            self.description = description

            self.objectives = objectives or []

            self.rewards = rewards or []

            self.completed = False


    def add_quest(quest):

        if quest not in store.active_quests:

            store.active_quests.append(
                quest
            )

    def complete_quest(quest):

        if quest in store.active_quests:

            store.active_quests.remove(
                quest
            )

            quest.completed = True

            store.completed_quests.append(
                quest
            )


#-------------------------------------------------
# TEST QUEST
#-------------------------------------------------

    missing_farmer_quest = Quest(

        quest_id="missing_farmer",

        title="The Missing Farmer",

        description="Investigate the disappearance near Ember Hollow.",

        objectives=[
            "Speak with Captain Rowan",
            "Search the barn"
        ]
    )