# The Lost Temple
# Devin Groghan


rooms = {
    'Jungle Entrance': {'North': 'Hall of Echoes', 'Item': None},
    'Hall of Echoes': {'South': 'Jungle Entrance', 'East': 'Trap Chamber', 'West': 'Underground River', 'Item': 'Torch'},
    'Trap Chamber': {'West': 'Hall of Echoes', 'North': 'Treasure Vault', 'Item': 'Rope'},
    'Treasure Vault': {'South': 'Trap Chamber', 'Item': 'Golden Key'},
    'Underground River': {'East': 'Hall of Echoes', 'North': 'Underground Garden', 'Item': 'Map'},
    'Underground Garden': {'South': 'Underground River', 'East': 'Final Gate', 'Item': 'Amulet'},
    'Final Gate': {'West': 'Underground Garden', 'Item': 'Temple Guardian'}
}

# Game setup
current_room = 'Jungle Entrance'
inventory = []  # Items held by the player
all_items = ['Torch', 'Rope', 'Map', 'Amulet', 'Golden Key']


print("Welcome to The Lost Temple!")
print("Explore the ancient ruins, collect all hidden items, and face the Temple Guardian.")
print("To win, collect every item before reaching the Final Gate.")
print("Move commands: North, South, East, West")
print("Other commands: 'inventory' to view items, 'exit' to quit.\n")


# Main loop
while True:
    print(f"You are in the {current_room}.")

    # Show available directions
    available_directions = [direction for direction in rooms[current_room] if direction != 'Item']
    print("You can go:", ', '.join(available_directions))

    # Show item in the room
    item_in_room = rooms[current_room]['Item']
    if item_in_room is not None and item_in_room not in inventory and item_in_room != 'Temple Guardian':
        print(f"You see a {item_in_room} here.")

    # Player input
    command = input("\nEnter a command: ").strip().capitalize()

    # Exit command
    if command.lower() == 'exit':
        print("You have left the temple.")
        break

    # Check inventory
    elif command.lower() == 'inventory':
        if inventory:
            print("You are carrying:", ', '.join(inventory))
        else:
            print("You are not carrying any items.")

    # Move between rooms
    elif command in ['North', 'South', 'East', 'West']:
        if command in rooms[current_room]:
            current_room = rooms[current_room][command]
            print(f"\nYou move {command}.\n")
        else:
            print("You can’t go that way.\n")

    # Pick up items
    elif command.lower().startswith('get '):
        requested_item = command[4:].strip().title()
        if item_in_room and requested_item == item_in_room and item_in_room != 'Temple Guardian':
            inventory.append(item_in_room)
            print(f"You picked up the {item_in_room}!\n")
            rooms[current_room]['Item'] = None  # Remove from room
        else:
            print("That item isn't here.\n")

    # Invalid command
    else:
        print("Invalid command. Try a direction (North, South, East, West) , 'get (item)', or 'inventory'.\n")

    # Check for game end conditions
    if current_room == 'Final Gate':
        if set(all_items).issubset(set(inventory)):
            print("\nYou stand before the Temple Guardian, holding all the sacred relics.")
            print("The Guardian lets you pass and steps aside. You have conquered The Lost Temple!")
            print("You Win!")
        else:
            print("\nYou have reached the Final Gate... but the Guardian blocks your path!")
            print("Without all the sacred items, you may not pass.")
            print("The Temple Guardian defeats you. Game Over.")
        break

    print("-" * 50)
