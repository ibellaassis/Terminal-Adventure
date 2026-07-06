# The abandoned manor

def start_game():
    print("========================")
    print("   THE ABANDONED MANOR  ")
    print("========================")

start_game()

import random
import time

inventory = []
health = 3
game_over = False

print("It is October 31st, 1923.")
time.sleep(2)
print("For over twenty years, the Ashcroft Manor has stood abandoned.")
time.sleep(2)
print("According to local legends, every member of the Ashcroft family vanished in a single night.")
time.sleep(2)
print("The police searched every room, every hallway, and every inch of the property.")
time.sleep(2)
print("No bodies were ever found.")
time.sleep(2)
print("Many people have entered the manor searching for treasure or answers.")
time.sleep(2)
print("None of them returned.")
time.sleep(3)
print("One rainy evening, you receive an anonymous letter.")
time.sleep(1.5)
print("""If you truly seek the truth, come to Ashcroft Manor before midnight. Bring your courage... you'll need it.""")
time.sleep(2)
print("Unable to resist your curiosity, you travel to the manor.")
time.sleep(1)
print("The iron gate slowly opens by itself.")
time.sleep(1)
print("As you step inside the mansion...")
time.sleep(3)
print("BANG!")
time.sleep(2)
print("The front door slams shut behind you.")
time.sleep(2)
print("The windows lock.")
time.sleep(2)
print("The lights go out.")
time.sleep(2)
print("A whisper echoes through the darkness.")
time.sleep(2)
print("""You may leave... if the manor allows it.""")
time.sleep(2)
print("Your objective: Escape the manor alive.")
time.sleep(2)

def show_stats():
    print("====================")
    print(f"Health: {health}")
    print(f"Inventory: {inventory}")
    print("====================")
    time.sleep(2)

def check_game_over():
    global game_over, health

    if health <= 0:
        print("You collapsed inside the manor...💀")
        print("GAME OVER 👻")
        game_over = True

print("MAP")
time.sleep(2)
print("       FRONT GATE")
print("                              │")
print("                              │")
print("                       Entrance Hall")
print("          ┌────────────┼────────────┐")
print("          │            │            │")
print("      Kitchen       Library      Upstairs")
print("          │            │            │")
print("      Pantry      Secret Door   Master Bedroom")
print("          │            │            │")
print("          └──────┐     │     ┌──────┘")
print("                 │     │     │")
print("              Basement Corridor")
print("                 │")
print("      ┌──────────┼──────────┐")
print("      │          │          │")
print("   Boiler     Laboratory   Chapel")
print("      │          │          │")
print("      └──────────┼──────────┘")
print("                 │")
print("            Final Chamber")
print("                 │")
print("              Escape?")
time.sleep(2)

print("You hear footsteps somewhere above you...")
time.sleep(2)

print("Where do you want to go?")
print("1. Kitchen")
print("2. Library")
print("3. Upstairs")

choice1 = int(input("(1-3): "))

if choice1 == 1:
    print("Broken plates cover the floor.")
    time.sleep(1)
    print("The smell of rotten food fills the room.")
    time.sleep(1)
    print("A rusty chandelier swings slowly above your head.")
    time.sleep(1)
    print("Something scratches inside the walls...")

    print("What do you do?")
    print("1. Search the cabinets")
    print("2. Open the refrigerator")
    print("3. Open the oven")

    kitchen_choice = int(input("> "))

    if kitchen_choice == 1:
        print("You search the cabinets...")

        import random
        event = random.randint(1, 3)

        if event == 1:
            print("You found a Matchbox 🔥")
            inventory.append("Matchbox")

        elif event == 2:
            print("A rat jumps out!")
            health -= 1
            print("Health -1")

        else:
            print("Nothing useful.")

    elif kitchen_choice == 2:
        print("You slowly open the refrigerator...")

        event = random.randint(1, 3)

        if event == 1:
            print("A bloody message is written inside:")
            print('"LEAVE BEFORE IT WAKES UP..."')

        elif event == 2:
            print("Cold air escapes... and something whispers your name.")
            print("You step back quickly.")

        else:
            print("It is empty... too empty.")

    elif kitchen_choice == 3:
        print("You open the oven...")

        event = random.randint(1, 2)

        if event == 1:
            print("You found a Crowbar 🛠")
            inventory.append("Crowbar")

        else:
            print("Burnt bones inside...")
            print("You feel sick.")
            health -= 1

elif choice1 == 2:
    print("The Library is silent... too silent.")
    time.sleep(1)
    print("Rows of ancient books stretch into the darkness.")
    time.sleep(1)
    print("The fireplace is burning... but there is no wood.")
    time.sleep(1)

    print("What do you do?")
    print("1. Search the bookshelves")
    print("2. Inspect the fireplace")
    print("3. Read a random book")

    library_choice = int(input("> "))

    if library_choice == 1:
        print("You run your fingers across the dusty books...")

        event = random.randint(1, 4)

        if event == 1:
            print("You found a Diary Page 📖")
            inventory.append("Diary Page")

        elif event == 2:
            print("A hidden map falls out of a book!")
            inventory.append("Map")

        elif event == 3:
            print("A book whispers your name...")
            print("You step back slowly.")

        else:
            print("A snake was inside the shelf!")
            print("It bites you!")
            health -= 1

    elif library_choice == 2:
        print("You approach the fireplace...")

        event = random.randint(1, 3)

        if event == 1:
            print("You discover a secret passage behind the bricks!")
            print("It leads deeper into the manor...")

        elif event == 2:
            print("The fire suddenly grows stronger...")
            print("Something is watching you from inside it.")

        else:
            print("Nothing but ash and silence.")

    elif library_choice == 3:
        print("You open a random book...")
        event = random.randint(1, 3)
        if event == 1:
            print("It tells the story of the Ashcroft family sacrifice...")
            print("Something evil is trapped beneath the manor.")
        elif event == 2:
            print("You read about a Family Crest that can open the final chamber.")
            inventory.append("Clue")
        elif event == 3:
            print("The pages are blank... but still warm.")
            time.sleep(1)
        else:
            print("You climb the old wooden stairs...")
            time.sleep(1)
            print("Every step echoes like a scream.")
            time.sleep(1)
            print("At the top, three doors stand in silence.")
            time.sleep(1)

    print("Where do you go?")
    print("1. Bedroom")
    print("2. Children's Room")
    print("3. Master Bedroom")

    upstairs_choice = int(input("> "))

    if upstairs_choice == 1:
        print("The bedroom is frozen in time.")
        time.sleep(1)

        print("What do you do?")
        print("1. Search the wardrobe")
        print("2. Look under the bed")

        bedroom_choice = int(input("> "))

        if bedroom_choice == 1:
            event = random.randint(1, 2)

            if event == 1:
                print("You found a Flashlight 🔦")
                inventory.append("Flashlight")
            else:
                print("Old clothes... nothing useful.")

        elif bedroom_choice == 2:
            event = random.randint(1, 3)

            if event == 1:
                print("A cold hand grabs your ankle!")
                print("You manage to escape... barely.")
                health -= 1
            else:
                print("Only dust and silence.")
            
    elif upstairs_choice == 2:
        print("Toys are scattered everywhere...")
        time.sleep(1)
        print("A music box is playing by itself.")

        print("What do you do?")
        print("1. Open the toy chest")
        print("2. Wind the music box")

        child_choice = int(input("> "))

        if child_choice == 1:
            event = random.randint(1, 2)

            if event == 1:
                print("You found a hidden Diary Page 📖")
                inventory.append("Diary Page")
            else:
                print("The chest is empty... but warm inside.")

        elif child_choice == 2:
            print("The music box stops...")
            print("A child's ghost appears.")
            print("She points toward the Library... then disappears.")

    elif upstairs_choice == 3:
        print("The Master Bedroom feels... wrong.")
        time.sleep(1)
        print("Someone was here recently.")

        print("What do you do?")
        print("1. Search the wardrobe")
        print("2. Open the chest")

        master_choice = int(input("> "))

        if master_choice == 1:
            print("You found a Flashlight 🔦")
            inventory.append("Flashlight")

        elif master_choice == 2:
            if "Crowbar" in inventory:
                print("You break the chest open with the Crowbar...")
                print("You found the Family Crest 🛡")
                inventory.append("Family Crest")
            else:
                print("The chest is locked tight... you need something to open it.")
            
        