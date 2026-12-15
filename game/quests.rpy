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
            self.completed_objectives = []

            self.rewards = rewards or []

            self.completed = False


    def add_quest(quest):

        if quest not in store.active_quests:

            store.active_quests.append(
                quest
            )

    def complete_quest_objective(quest, objective):

        if quest not in store.active_quests:
            return False

        if objective not in quest.objectives:
            return False

        completed = getattr(quest, "completed_objectives", [])
        if objective in completed:
            return False

        completed.append(objective)
        quest.completed_objectives = completed

        if len(completed) == len(quest.objectives):
            complete_quest(quest)

        return True

    def grant_quest_rewards(quest):

        for reward in getattr(quest, "rewards", []):
            reward_type = reward.get("type")

            if reward_type == "xp":
                amount = max(0, int(reward.get("amount", 0)))
                if amount:
                    gain_exp(amount)
                    renpy.notify(f"Quest reward: {amount} XP")

            elif reward_type == "item":
                item = reward.get("item")
                quantity = max(1, int(reward.get("quantity", 1)))
                if item is not None:
                    for _ in range(quantity):
                        add_item(item)
                    renpy.notify(
                        f"Quest reward: {item.name} x{quantity}"
                    )

    def complete_quest(quest):

        if quest not in store.active_quests:
            return False

        store.active_quests.remove(quest)

        quest.completed = True

        store.completed_quests.append(quest)
        grant_quest_rewards(quest)
        renpy.notify(f"Quest complete: {quest.title}")
        return True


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
        ],
        rewards=[
            {"type": "xp", "amount": 50},
            {"type": "item", "item": health_potion, "quantity": 1},
        ]
    )