import random


def play_game():
    print("=====================")
    print("Terminal Adventure")
    print("=====================")
    print("You wake up in a mysterious forest.")
    print("Choose where to go next:")
    print("1) Enter the cave")
    print("2) Follow the river")
    print("3) Climb the hill")
    print("4) Quit")

    inventory = []

    while True:
        choice = input("What do you do? ").strip().lower()

        if choice in {"1", "enter the cave", "cave"}:
            print("You step into a dark cave.")
            if "lantern" not in inventory:
                print("You find a lantern and pick it up.")
                inventory.append("lantern")
            else:
                print("The cave is empty now.")

        elif choice in {"2", "follow the river", "river"}:
            print("You follow the river and reach a wooden bridge.")
            if "lantern" in inventory:
                print("The lantern helps you spot a hidden key.")
                inventory.append("key")
            else:
                print("It is too dark to see clearly.")

        elif choice in {"3", "climb the hill", "hill"}:
            print("You climb the hill and find an old tower.")
            if "key" in inventory:
                print("You unlock the tower and find a chest of gold!")
                print("You win the adventure!")
                break
            else:
                print("The tower door is locked. You need a key.")

        elif choice in {"4", "quit", "exit"}:
            print("You leave the adventure for now.")
            break

        else:
            print("Please choose 1, 2, 3, or 4.")

        print("Inventory:", inventory if inventory else "nothing")


play_game()
