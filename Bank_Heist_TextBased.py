# Sarah Williams
# TextBasedGame.py - Final Project: Bank Heist Survival
# You must collect all required items, call for help, and restore power before entering the Vault to win.

# ---------- Function Definitions ----------

def show_instructions():
    """Display the game instructions and available commands."""
    print("\n==============================")
    print(" BANK HEIST SURVIVAL ")
    print("==============================")
    print("You are trapped in a bank during a robbery!")
    print("Collect all required items, call for help, and restore power before confronting the robber in the Vault.")
    print("\nCommands:")
    print("  go [North, South, East, West]  - move between rooms")
    print("  get [item name]                - collect an item from the room")
    print("  exit                           - quit the game")
    print("==============================\n")
show_instructions()


def show_status(current_room, inventory, rooms):
    """Display the player's current status, room, and visible item."""
    print(f"\nYou are in the {current_room}")
    print(f"Inventory: {inventory if inventory else '[]'}")

    # Only display item if present, DO NOT prompt here
    room_item = rooms[current_room].get('item', '')
    if room_item and room_item not in inventory:
        print(f"You see a {room_item} here.")
    else:
        print("There's nothing useful here.")
    print("------------------------------")


# Main Game Function

def main():
    # Game setup (room connections and items)
    rooms = {
        'Main Lobby': {'North': 'Records Room', 'East': 'Break Room', 'West': 'Private Office', 'South': 'Storage Room'},
        'Private Office': {'East': 'Main Lobby', 'item': 'Flashlight'},
        'Records Room': {'South': 'Main Lobby', 'item': 'Vault Keys'},
        'Break Room': {'West': 'Main Lobby', 'item': 'Shield'},
        'Storage Room': {'North': 'Main Lobby', 'South': 'Staff Restroom', 'item': 'Cellphone'},
        'Staff Restroom': {'North': 'Storage Room', 'East': 'Security Room', 'item': 'Battery'},
        'Security Room': {'West': 'Staff Restroom', 'East': 'Vault', 'item': 'Breaker'},
        'Vault': {'West': 'Security Room', 'item': 'Robber'}  # villain room
    }

    current_room = 'Main Lobby'
    inventory = []
    help_called = False
    power_restored = False

    show_instructions()

    while True:
        show_status(current_room, inventory, rooms)

        move = input("Enter your move (go [direction], or 'exit' to quit): ").strip().lower()

        if move == 'exit':
            print("Game ended. Thanks for playing!")
            break

        # Move commands
        if move.startswith('go '):
            direction = move.split()[1].capitalize()
            if direction in rooms[current_room]:
                next_room = rooms[current_room][direction]

                # Restrict dark rooms without flashlight
                if next_room in ['Records Room', 'Storage Room', 'Staff Restroom', 'Break Room'] and 'Flashlight' not in inventory:
                    print("It's too dark. You need to get the flashlight first — go west to find it.")
                    continue

                current_room = next_room
                print(f"You moved to the {current_room}.")
                # Security room condition
                if current_room == 'Security Room' and help_called:
                    if not power_restored:
                        print("You need to 'get breaker' to restore power before proceeding.")
                    else:
                        print("Power has been restored. You can now go east to the Vault.")

                # Vault WIN/LOSE condition
                if current_room == 'Vault':
                    required_items = ['Flashlight', 'Vault Keys', 'Shield', 'Cellphone', 'Battery', 'Breaker']
                    if all(item in inventory for item in required_items) and help_called and power_restored:
                        print("\nYou confronted the robber! The police are on their way. You win!")
                    else:
                        print("\nYou entered the Vault unprepared. The robber caught you. GAME OVER.")
                    break

                # Item logic
                item = rooms[current_room].get('item')
                if item and item not in inventory:
                    pick = input(f"You see a {item} here. Do you want to pick it up? (yes/no) ").lower()

                    if pick == 'yes':
                        inventory.append(item)
                        rooms[current_room]['item'] = ''  # remove from room after collecting
                        print(f"{item} added to your inventory!")

                        # Story game progression logic
                        if item == 'Cellphone':
                            print("You now need the battery to call for help!")
                        elif item == 'Battery' and 'Cellphone' in inventory and not help_called:
                            print("You insert the battery into the cellphone and call for help!")
                            help_called = True
                        elif item == 'Breaker' and help_called and not power_restored:
                            print("You flipped the breaker and restored power to the bank.")
                            power_restored = True

                    elif pick == 'no':
                        print("Okay, what's your next move?")
                    else:
                        print('Invalid. Please type "yes" or "no".')
                else:
                        print('You cant go that way')

                # Security Room event
                if current_room == 'Security Room' and help_called:
                    if not power_restored:
                        print("You need to 'get breaker' to restore power before proceeding.")
                    else:
                        print("Power has been restored. You can now go east to the Vault.")

                # Vault WIN/LOSE condition
                if current_room == 'Vault':
                    required_items = ['Flashlight', 'Vault Keys', 'Shield', 'Cellphone', 'Battery', 'Breaker']
                    if all(item in inventory for item in required_items) and help_called and power_restored:
                        print("\nYou confronted the robber! The police are on their way. You win!")
                    else:
                        print("\nYou entered the Vault unprepared. The robber caught you. GAME OVER.")
                    break



        # GET command
        elif move.startswith('get '):
            item_name = move.split(' ', 1)[1].title()
            room_item = rooms[current_room].get('item')

            if room_item and room_item.lower() == item_name.lower():
                if item_name not in inventory:
                    inventory.append(item_name)
                    print(f"You picked up the {item_name}!")
                    rooms[current_room]['item'] = ''
                else:
                    print(f"You already have the {item_name}.")
            else:
                print(f"There's no {item_name} here.")

        else:
            print("Invalid command. Try again ('go north' or 'get flashlight').")


# Run the Game
if __name__ == "__main__":
    main()
