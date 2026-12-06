"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}

# The four directions a player is allowed to move.
valid_directions = ("north", "south", "east", "west")

# Set the player's starting room for the simplified prototype.
current_room = "Great Hall"

# Show the player how to play.
print("Simplified Dragon Text Game")
print("Move commands: go north, go south, go east, go west")
print('Type "exit" to leave the game.')

# Gameplay loop: repeats until the player's room is "exit".
while current_room != "exit":
    # 1. Display the current room.
    print(f"\nYou are in the {current_room}")

    # 2. Prompt for a movement command or "exit".
    #    strip() removes extra spaces; lower() ignores letter case.
    command = input("Enter your move: ").strip().lower()
    words = command.split()

    # 3. Branch for exit, a valid move, or invalid input.
    if command == "exit":
        # Exit: set the room to "exit" so the loop ends.
        current_room = "exit"
    elif len(words) == 2 and words[0] == "go" and words[1] in valid_directions:
        direction = words[1]
        if direction in rooms[current_room]:
            # 4. Update the room only after a valid movement command.
            current_room = rooms[current_room][direction]
        else:
            # A real direction, but this room has no door that way.
            print("You can't go that way!")
    else:
        # Invalid input: tell the player what went wrong.
        print('Invalid command! Enter "go north", "go south", "go east", '
              '"go west", or "exit".')

# 5. The exit condition was reached, so the game ends.
print("Thanks for playing. Goodbye!")
