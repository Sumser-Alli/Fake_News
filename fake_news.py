import random

subjects = [
    "Sumser",
    "Juber",
    "Tahir",
    "Zahir",
    "Monkeys"
]

actions = [
    "smashes",
    "toileet",
    "playing",
    "craying",
    "bathing"
]

places_or_things = [
    "at bedroom",
    "in the sky",
    "at the temple",
    "at india gate",
    "in the drain"
]


while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    places_or_thing = random.choice(places_or_things)

    headline = f" BREAKING NEWS: {subject} {action} {places_or_thing} "
    print("\n" + headline)

    user_input = input("\nDo you want another head line? (yes/no)").strip().lower()
    if user_input == "no":
        break

print("\nThanks for making the fake News headline.Have a fun day")