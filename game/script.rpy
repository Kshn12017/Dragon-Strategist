define p = Character("Strategist")
define farmer = Character("Farmer")
define guard = Character("Captain Rowan")

default clues = []

image airship = Transform("images/airship.png", xysize=(1920, 1080))
image village = Transform("images/village.png", xysize=(1920, 1080))
image barn = Transform("images/barn.png", xysize=(1920, 1080))
image village_night = Transform("images/village_night.png", xysize=(1920, 1080))

init python:
    def add_clue(clue):
        if clue not in store.clues:
            store.clues.append(clue)


#label splashscreen:

#    scene airship

#    centered "{size=70}DRAGON STRATEGIST{/size}"

#    pause 1.0

#    return

label start:

    show screen menu_keybind

    $ add_item(basic_sword)
    $ add_item(basic_staff)
    $ add_item(leather_armor)
    $ add_item(guardian_charm)

    $ add_item(health_potion)
    $ add_item(goblin_fang)

    $ equip_weapon(basic_sword)

    $ add_quest(missing_farmer_quest)

    "Combat Test"

    $ active_companions = [first_waifu]

    $ enemies = spawn_enemies(["goblin", "goblin", "goblin_archer"])
    $ start_battle(enemies)

    "A mixed goblin group appears."
    "Observe how each enemy carries its own skills and resources."

    show screen battle_screen

    while battle_active and get_primary_enemy() and get_primary_enemy().hp > 0 and player_hp > 0:
        $ renpy.pause()

    hide screen battle_screen

    jump after_start

label after_start:

    play music "audio/mystery.ogg" fadein 2.0

    scene airship
    with fade

    "The Kingdom of Asteria."

    "A land shaped by dragons."

    "You are a Strategic Investigator."

    "Your assignment takes you toward the frontier village of Ember Hollow."

    jump airship_scene


label airship_scene:

    scene airship
    with dissolve

    "The airship drifts silently above the mountain range."

    "Snow-covered peaks stretch endlessly across the horizon."

    "Passengers whisper nervously."

    farmer "Have you heard?"

    farmer "They say a dragon attacked Ember Hollow."

    farmer "Whole farms burned overnight."

    p "Rumors are not evidence."

    farmer "Maybe."

    farmer "But people don't invent dragon attacks."

    "Suddenly..."

    "A crimson flash illuminates the distant valley."

    "The captain orders an emergency descent."

    jump village_arrival


label village_arrival:

    scene village
    with fade

    "Hours later."

    "The airship arrives at Ember Hollow."

    "Smoke still rises from the damaged settlement."

    guard "You're the investigator?"

    p "I am."

    guard "Good."

    $ complete_quest_objective(missing_farmer_quest, "Speak with Captain Rowan")

    guard "We already know what happened."

    guard "A dragon attacked."

    p "Perhaps."

    p "But I'd prefer to verify that myself."

    guard "Suit yourself."

    jump investigation_hub


label investigation_hub:

    scene village
    with dissolve

    menu:

        "Investigate Burned Barn":
            call investigate_barn from _call_investigate_barn
            jump investigation_hub

        "Interview Witness":
            call investigate_witness from _call_investigate_witness
            jump investigation_hub

        "Inspect Animal Corpses":
            call investigate_animals from _call_investigate_animals
            jump investigation_hub

        "Review Clues":
            call review_clues from _call_review_clues
            jump investigation_hub

        "Finish Investigation":
            jump deduction_phase


label investigate_barn:

    $ complete_quest_objective(missing_farmer_quest, "Search the barn")

    scene barn
    with dissolve

    if "Burn Marks" not in clues:

        $ add_clue("Burn Marks")

        p "Interesting."

        p "The structure burned."

        p "Yet the surrounding area remains largely intact."

        p "Dragon fire should have spread much further."

        p "This damage appears controlled."

    else:

        p "I've already inspected the barn."

    return


label investigate_witness:

    scene village
    with dissolve

    if "Witness Contradiction" not in clues:

        $ add_clue("Witness Contradiction")

        farmer "I saw it!"

        farmer "The dragon came from the clouds!"

        p "And then?"

        farmer "It swooped down and burned everything."

        "Several minutes later..."

        farmer "Wait..."

        farmer "Actually, I remember it emerging from the forest."

        p "From the forest?"

        farmer "I think so."

        p "Your account has changed."

        p "That concerns me."

    else:

        p "The witness has nothing new to offer."

    return


label investigate_animals:

    scene barn
    with dissolve

    if "Animal Evidence" not in clues:

        $ add_clue("Animal Evidence")

        "Several livestock carcasses lie near the ruins."

        p "No claw marks."

        p "No burn injuries."

        p "Curious."

        p "These animals died before the fire."

        p "Whatever happened here started earlier than people think."

    else:

        p "Nothing else stands out."

    return


label review_clues:

    scene village
    with dissolve

    "Collected Clues:"

    if len(clues) == 0:

        "No clues collected."

    else:

        python:
            for clue in clues:
                renpy.say(None, clue)

    return


label deduction_phase:

    scene village_night
    with fade

    "Night falls over Ember Hollow."

    "You organize your notes and review the evidence."

    p "Time to draw a conclusion."

    menu:

        "A Dragon Attacked":
            jump dragon_answer

        "A Rogue Mage Attacked":
            jump mage_answer

        "The Attack Was Staged":
            jump staged_answer


label dragon_answer:

    p "The culprit was a dragon."

    jump ending_bad


label mage_answer:

    p "The culprit was a rogue mage."

    jump ending_bad


label staged_answer:

    p "The attack was staged."

    if (
        "Burn Marks" in clues and
        "Witness Contradiction" in clues and
        "Animal Evidence" in clues
    ):

        jump ending_good

    else:

        jump ending_bad


label ending_good:

    scene village_night
    with fade

    p "The evidence doesn't support a dragon attack."

    p "Someone carefully orchestrated this incident."

    p "The fire was only a distraction."

    "A larger conspiracy begins to emerge."

    "Far beyond Ember Hollow, unseen forces are already moving."

    "The investigation has only begun."

    centered "{size=60}PROLOGUE COMPLETE{/size}"

    stop music fadeout 3.0

    return


label ending_bad:

    scene village_night
    with fade

    p "The evidence is incomplete."

    p "I cannot confidently support this conclusion."

    "The truth remains hidden."

    "For now."

    centered "{size=60}PROLOGUE COMPLETE{/size}"

    stop music fadeout 3.0

    return