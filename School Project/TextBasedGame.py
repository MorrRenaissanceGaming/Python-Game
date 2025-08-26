import os

def prompt():
    print("\t\tWelcome to my game\n\n\
You must collect all ten items before fighting the boss.\n\n\
Moves:\t'go {direction}' (travel north, south, east, or west)\n\
\t'get {item}' (add nearby item to inventory)\n")

    input('Press any key to continue...')

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')





rooms = {
    'Entrance': {'North': 'Hall of the Fallen'},
    'Hall of the Fallen': {'South': 'Entrance', 'North': 'Gate of Uriel', 'Item': 'Aether Rifle'},
    'Gate of Uriel': {'South': 'Hall of the Fallen', 'North': 'Garden of Eden', 'East': 'Behemoth Grave', 'West': 'Nephilim Chamber', 'Item': 'Gloves'},
    'Nephilim Chamber': {'North': 'Cerberus Room', 'East': 'Gate of Uriel', 'Item': 'Shield'},
    'Cerberus Room': {'South': 'Nephilim Chamber', 'East': 'Garden of Eden', 'Item': 'Holy Chest Plate'},
    'Garden of Eden': {'North': 'Lucifer Armory', 'South': 'Gate of Uriel', 'East': 'Leviathan Throne', 'West': 'Cerberus Room', 'Item': 'Potion'},
    'Leviathan Throne': {'South': 'Behemoth Grave', 'West': 'Garden of Eden', 'Item': 'Bow'},
    'Behemoth Grave': {'North': 'Leviathan Throne', 'West': 'Gate of Uriel', 'Item': 'Demiurge Key'},
    'Lucifer Armory': {'North': 'Metatron Library', 'South': 'Garden of Eden', 'Item': 'Grand Helm'},
    'Metatron Library': {'North': 'Room of the Flame', 'South': 'Lucifer Armory', 'Item': 'Book'},
    'Room of the Flame': {'North': 'Heaven Hollow', 'South': 'Metatron Library', 'Item': 'Seraph Sword'},
    'Heaven Hollow': {'South': 'Room of the Flame', 'Boss': 'Demiurge'}

}


vowels = ['a', 'e', 'i', 'o', 'u']

inventory = []

current_room = 'Entrance'

msg = ''

clear()
prompt()


while True:

    clear()

    #Displaying info to player
    print(f'I am in the {current_room}\nInventory : {inventory}\n{"-" * 27}')

    print(msg)

    #Items information
    if "Item" in rooms[current_room].keys():

        nearby_item = rooms[current_room]['Item']

        if nearby_item not in inventory:

            if nearby_item[-1] == 's':
                print(f'You see {nearby_item}')

            elif nearby_item[0] in vowels:
                print(f'You see an {nearby_item}')

            else:
                print(f'You see a {nearby_item}')

    if 'Boss' in rooms[current_room].keys():

        if len(inventory) < 10:
            print(f'You lost a fight with {rooms[current_room]['Boss']}.')
            break

        else:
            print(f'You beat {rooms[current_room]['Boss']}!')

    user_input = input("Enter your move:\n")

    next_move = user_input.split(' ')

    action = next_move[0].title()

    item = 'Item'
    direction = 'null'

    if len(next_move) > 1:
        item = next_move[1:]
        direction = next_move[1].title()

        item = ' '.join(item).title()

    if action == 'Go':
        try:
            current_room = rooms[current_room][direction]
            msg = f'You traveled {direction}.'
        except:
            msg = f'You cannot go that way.'


    elif action == 'Get':
        try:
            if item == rooms[current_room]['Item']:

                if item not in inventory:

                    inventory.append(rooms[current_room]['Item'])
                    msg = f'{item} retrieved!'

                else:
                    msg = f'You already have the {item}'

            else:
                msg = f'Cannot find {item}.'

        except:
                msg = f'Cannot find {item}.'


    elif action == 'Exit':
        break

    else:
        msg = 'Invalid Command'