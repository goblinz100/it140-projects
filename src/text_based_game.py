"""Project Two starter for the student's text-based adventure game."""

# Brandon Elkins


def show_instructions():
    """Display the game objective and available commands."""
    print("Blackwater Light Text Adventure Game")
    print("Collect 6 items to relight the beacon, or be taken by the Drowned Keeper.")
    print("Move commands: go south, go north, go east, go west")
    print("Add to Inventory: get 'item name'")


def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
    # Show the current room and the current inventory.
    print(f"\nYou are in the {current_room}")
    print(f"Inventory: {inventory}")

    # Show the current-room item when one is available.
    item = rooms[current_room].get("item")
    if item:
        print(f"You see a {item}")
    print("----------------------")


def main():
    """Run the main gameplay loop."""
    # A dictionary linking a room to other rooms and linking one item
    # for each room except the Start room and the villain room.
    rooms = {
        "Keeper's Cottage": {"north": "Watch Room", "south": "Boathouse",
                             "east": "Supply Shed", "west": "Kitchen"},
        "Watch Room": {"north": "Lamp Room", "south": "Keeper's Cottage",
                       "east": "Radio Room", "west": "Library",
                       "item": "Fresnel Lens"},
        "Library": {"east": "Watch Room", "south": "Kitchen",
                    "item": "Keeper's Logbook"},
        "Kitchen": {"north": "Library", "east": "Keeper's Cottage",
                    "item": "Box of Matches"},
        "Radio Room": {"west": "Watch Room", "item": "Iron Key"},
        "Supply Shed": {"west": "Keeper's Cottage", "item": "Brass Wrench"},
        "Boathouse": {"north": "Keeper's Cottage", "item": "Can of Lamp Oil"},
        "Lamp Room": {"south": "Watch Room", "item": "Drowned Keeper"},  # villain
    }

    valid_directions = ("north", "south", "east", "west")
    villain_room = "Lamp Room"
    total_items = 6               # the number of items needed to win

    # Set the player's starting room (it has no item) and an empty inventory.
    current_room = "Keeper's Cottage"
    inventory = []

    show_instructions()

    # Gameplay loop: runs until the player has won or lost.
    while True:
        # Entering the villain's room ends the game: win with all items,
        # lose without them.
        if current_room == villain_room:
            if len(inventory) == total_items:
                print("\nCongratulations! You have collected all items and "
                      "relit the beacon!")
                print("The Drowned Keeper fades into the fog.")
            else:
                print("\nThe Drowned Keeper drags you into the sea... GAME OVER!")
            print("Thanks for playing the game. Hope you enjoyed it.")
            break

        show_status(current_room, inventory, rooms)

        # Get the command and split it into an action and a target.
        command = input("Enter your move: ").strip()
        words = command.split(maxsplit=1)
        action = words[0].lower() if words else ""
        target = words[1].strip().lower() if len(words) == 2 else ""

        if action == "go" and target in valid_directions:
            if target in rooms[current_room]:
                # Valid move: use the dictionary to find the new room.
                current_room = rooms[current_room][target]
            else:
                print("You can't go that way!")

        elif action == "go":
            print("Invalid direction! Use north, south, east, or west.")

        elif action == "get" and target:
            room_item = rooms[current_room].get("item")
            if room_item and target == room_item.lower():
                # Valid item: add it to the inventory and remove it from the room.
                inventory.append(room_item)
                del rooms[current_room]["item"]
                print(f"{room_item} retrieved!")
            else:
                print(f"Can't find {command[4:].strip()} here!")

        else:
            print("Invalid command!")


if __name__ == "__main__":
    main()
