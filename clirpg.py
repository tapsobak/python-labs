# Build a CLI RPG game following the instructions from the course.

# Ask the player for their name.

# Display a message that greets them and introduces them to the game world.

# Present them with a choice between two doors.

# If they choose the left door, they'll see an empty room.

# If they choose the right door, then they encounter a dragon.
 
# In both cases, they have the option to return to the previous room or interact further.

# When in the seemingly empty room, they can choose to look around. If they do so, they will find a sword. They can choose to take it or leave it.

# When encountering the dragon, they have the choice to fight it.

# If they have the sword from the other room, then they will be able to defeat it and win the game.

# If they don't have the sword, then they will be eaten by the dragon and lose the game.


# CODE
# Getting ready to ignite!!!
print("Test 1 2 3....")
print("Lets gooooo!!!")

name = input("What is your name? ")
greeting = "Hello"
print(f"{greeting} {name}")
print("--- Welcome to the Clipping game ---")
has_sword = False

while True:
    door_option = int(input("Press 1 to choose left door and 2 for right door: "))
    if door_option == 1:
        print("Welcome to the Empty Room!")
        look_around = input("Do you want to look around? y/n ")
        if look_around.lower() == 'y':
            print("You've found a sword!")
            take_sword = input("Do you want to take the sword? y/n ")
            if take_sword.lower() == 'y':
                has_sword = True
                print("You've got the sword, go fight that dragon in room 2 aka right door. ")
            else:
                print("You are not a true warrior :) ")
        else:
            print("Feel free to exit")

    elif door_option == 2:
        print("You've encountered a dragon!")
        fight_dragon = input("Do you want to fight the dragon? y/n ")
        if fight_dragon.lower() == 'y' and has_sword == True:
            print("You've fought and defeated the dragon.")
            print("Bye!")
            break
        else:
            print("No sword, You've lost. You have been eaten.")
            print("Go to door 1 aka left door, get a sword and come redeem yourself. ")
    else:
        print("Invalid option. Please choose 1 or 2.")