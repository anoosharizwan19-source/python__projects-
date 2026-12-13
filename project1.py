name = input("Hey type your name? ")
print("Hello " + name + "! Welcome to my game.")
should_we_play = input("Do you want to play a game? (yes/no) ").lower()
if should_we_play == "yes":
    print("Great! Let's start the game.")
    direction = input("You are in a dark room. Do you want to go left or right? (left/right) ").lower()
    if direction == "left":
        print("You chose to go left.")
    elif direction == "right":
        choice = input("You encounter a monster! Do you want to fight or run? (fight/run) ").lower()
        if choice == "fight":
            print("You chose to fight the monster!")
        else:
            print("You chose to run from the monster.")
    else:
        print("Invalid choice. You stand there indecisively.")
else:
    print("No worries! Maybe next time.")
    