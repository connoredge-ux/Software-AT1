class player:
    def __init__(self):
        self.energy = 50
        self.focus = 50
        self.mood = 50
        self.screentime = 0
        self.exercisetime = 0


class location:
    def __init__(self, name, description, directions, items):
        self.name = name
        self.description = description
        self.directions = directions
        self.items = items

    def display(self):
        print('\n' + '='*50)
        print(self.name)
        print('='*50)
        print(self.description)

        if self.directions:
            print('\nRooms:')
            for direction, room in self.directions.items():
                print(f' - {direction}: {room}')

        if self.items:
            print('\nItems:')
            for item in self.items:
                print(f' - {item}')

class game: 
    def __init__(self):
        self.player = player()
        self.location = 'Wake up'
        self.game_over = False
        
        self.locations = {
            'Wake up': location('Bedroom', 'Your bedroom. The alarm is buzzing on the nightstand', {'north': 'Kitchen'}, ["alarm", 'phone']), 

            'Kitchen': location('Kitchen', 'The kitchen smells of breakfast. Time to eat?', {'east': 'School'}, ['cereal', 'phone']),

            'School': location('School', 'You arrive at school ready for the day', {'north': 'Gym', 'south': 'Library'}, ['worksheet']),

            'Gym': location('Gym', 'A spacious gym full of workout equipment', {'south': 'Library', 'west': 'Living Room'}, ['weights', 'field']),

            'Library': location('Library', 'A quiet library filled with learning opportunities', {'north': 'Gym', 'west': 'Living Room'}, ['computer', 'books']),

            'Living Room': location('Living Room', 'You sit on the couch', {'west': 'Bed'}, ['tv', 'bookcase', 'controller']),

            'Bed': location('Bedroom', 'Time to end the day...', {}, [])
        }
    
    def display_stats(self):
        print(f'\nEnergy: {self.player.energy}  Focus: {self.player.focus}  Mood: {self.player.mood}')
        print(f"Screen time: {self.player.screentime}h  Exercise: {self.player.exercisetime}h\n")

    def interact(self, item_name):
        interactions = {
            'alarm': ('Snooze alarm', 'Wake up'),
            'phone': ('Check messages', 'Ignore it'),
            'cereal': ('Make a bowl of cereal', 'Leave it'),
            'worksheet':('Do some work', 'Zone out'),
            'weights': ('Do some reps', 'Skip exercise'),
            'field': ('Run around', 'Sit down'),
            'computer':('Study', 'Play games'),
            'books':('Study', 'Browse phone instead'),
            'tv':('Watch a cartoon', 'Watch a documentary'),
            'bookcase':('Find a book to read', 'Organise shelves'),
            'controller':('Play some games', 'Put the controller down')
        }  

        if item_name not in interactions:
            return
        
        action_a, action_b = interactions[item_name]
        print('\n' + '='*50)
        print(f'\n(a) {action_a}')
        print(f'(b) {action_b}\n')

        choice = input('Choose (A) or (B): ').upper()

        if item_name == 'alarm':
            if choice == 'A':
                self.player.energy -= 5 
                print('\nYou snooze the alarm. (-5 energy)')
            else:
                self.player.energy += 5
                print('\nYou get up right away. (+5 energy)')

        elif item_name == 'phone':
            if choice == 'A':
                self.player.screentime += 0.5
                self.player.mood += 5
                print('\nYou check your messages. (+5 mood)')
            else:
                self.player.focus += 5
                print('\nYou ignore the phone. (+5 focus)')
        
        elif item_name == 'cereal':
            if choice == 'A':
                self.player.energy += 5
                print('\nYou eat a bowl of cereal. (+5 energy)')
            else:
                print('\nYou leave the cereal alone.')
        
        elif item_name in ('weights', 'field'):
            if choice == 'A':
                self.player.energy += 15
                self.player.mood += 10
                self.player.exercisetime += 0.5
                print('\nGreat workout! (+15 energy, +10 mood)')
            else:
                print('\nYou skip exercise.')

        elif item_name == 'computer':
            if choice == 'A':
                self.player.focus += 15
                print('\nYou study hard. (+15 focus)')
            else:
                self.player.mood += 5
                self.player.focus -= 10
                self.player.screentime += 1
                print('\nYou play games instead. (+5 mood, -10 focus)')
        
        elif item_name == 'books':
            if choice == 'A':
                self.player.focus += 15
                print('\nYou spend time reading. (+15 focus)')
            else:
                self.player.focus -= 5
                print('\nYou browse your phone instead. (-5 focus)')

        elif item_name == 'tv':
            if choice == 'A':
                self.player.mood += 10
                self.player.screentime += 1
                print('\nYou found some cartoons to watch, they were pretty entertaining (+10 mood)')
            else:
                self.player.focus += 10
                self.player.mood += 5
                self.player.screentime += 1
                print('\nYou learnt some fascinating stuff while watching the documentary (+5 focus, +5 mood)')

        elif item_name == 'bookcase':
            if choice == 'A':
                self.player.focus +=  10
                self.player.mood += 5
                print('\n(+10 focus, +5 mood)')
            else:
                self.player.focus += 1
                print("\n You rearranged the books in a different order. Couldn't find a better way to spend your time (+1 focus)")
        
        elif item_name == 'controller':
            if choice == 'A':
                self.player.mood += 10
                self.player.focus -= 5
                print('\nYou turn on your gameing console and play some games')
            else: 
                print('\nYou put down the controller. Not really in the mood for games anyway')

    def move(self, direction):
        current = self.locations[self.location]
        if direction in current.directions:
            self.location = current.directions[direction]
        else:
            print("\nCan't go that way!\n")
    
    def get_ending(self):
        health_score = (self.player.energy + self.player.focus + self.player.mood) / 3
        
        if health_score >= 75 and self.player.screentime <= 3 and self.player.exercisetime >= 0.5:
            title = 'GREAT DAY'
            message = 'You end the day feeling amazing! You made excellent choices today.'
        elif health_score >= 55:
            title = 'AVERAGE DAY'
            message = 'You end the day feeling okay. You could improve your digital wellbeing habits.'
        else:
            title = 'ROUGH DAY'
            message = 'You collapse into bed exhausted. Too much screen time left you drained.'
        
        return {'title': title, 'message': message}
    
    def display_ending(self):
        ending = self.get_ending()
        print('\n' + '='*50)
        print(ending['title'])
        print('='*50)
        print(ending['message'])
        print('='*50)
        print('Thanks for playing!')
        print('='*50)
    
    def bed_ending(self):
        print('\n' + '='*50)
        print('(a) Go to sleep')
        print('(b) Check social media')
        print('='*50)
        
        choice = input('\nChoose (A) or (B): ').upper()
        
        if choice == 'A':
            self.player.energy += 10
            print('\nYou go to sleep. (+10 energy)')
        else:
            self.player.screentime += 1
            self.player.energy -= 5
            print('\nYou stay up on social media. (-5 energy)')
        
        self.display_ending()
        self.game_over = True

    def play(self):
        print('\n' + '='*50)
        print("DIGITAL WELLBEING GAME")
        print('='*50)
        input('\nEnter to start: ')
            
        while not self.game_over:
            if self.location == 'Bed':
                self.locations[self.location].display()
                self.display_stats()
                self.bed_ending()
                continue
            
            self.locations[self.location].display()
            self.display_stats()

            command = input("What do you do? (north/south/east/west or [item name]): ")
            current = self.locations[self.location]

            if command in current.directions:
              self.move(command)
            elif command in current.items:
                if input(f"\nInteract with {command}? (yes/no): ").lower() in ["yes", "y"]:
                    self.interact(command)
            else:
                if command:
                    print('Not found')

game = game()
game.play()