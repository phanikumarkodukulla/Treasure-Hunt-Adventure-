import random

def print_intro():
    print("\n🏴‍☠️ TREASURE HUNT ADVENTURE 🏴‍☠️")
    print("Find the hidden treasure before your health reaches 0!")
    print("Good luck, adventurer!\n")

def explore():
    events = [
        ("treasure", random.randint(20, 50)),
        ("monster", random.randint(10, 30)),
        ("trap", random.randint(5, 20)),
        ("nothing", 0),
        ("healing", random.randint(10, 25))
    ]
    return random.choice(events)

def main():
    print_intro()

    health = 100
    gold = 0
    turns = 0

    while health > 0:
        print("\n--------------------------")
        print(f"Health: {health}")
        print(f"Gold: {gold}")
        print("--------------------------")

        choice = input("Explore a new area? (yes/no): ").lower()

        if choice == "no":
            break

        turns += 1

        event, value = explore()

        if event == "treasure":
            gold += value
            print(f"💰 You found a treasure chest with {value} gold!")

        elif event == "monster":
            health -= value
            print(f"👹 A monster attacked you!")
            print(f"You lost {value} health.")

        elif event == "trap":
            health -= value
            print(f"⚠️ You stepped on a trap!")
            print(f"You lost {value} health.")

        elif event == "healing":
            health += value
            if health > 100:
                health = 100
            print(f"❤️ You found a healing potion!")
            print(f"You recovered {value} health.")

        else:
            print("🌲 Nothing happened here.")

        if gold >= 200:
            print("\n🎉 AMAZING! You found enough treasure to win!")
            break

    print("\n===== GAME OVER =====")
    print(f"Turns Played: {turns}")
    print(f"Final Health: {health}")
    print(f"Final Gold: {gold}")

    if gold >= 200:
        print("🏆 VICTORY!")
    elif health <= 0:
        print("☠️ You were defeated during your adventure.")
    else:
        print("🚪 You left the adventure early.")

if __name__ == "__main__":
    main()
