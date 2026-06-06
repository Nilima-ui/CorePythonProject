
# Define the function start_game() to display the game introduction
from random import choice


def start_game():
    print("Welcome to the Adventure Game!")
    print("You find yourself in a mysterious forest with two paths ahead.")
    print("Do you choose the left path or the right path?")
    #Ask the player for their name and store it in a variable
    player_name = input("Please enter your name: ")
    print(f"Hello, {player_name}! Let's begin your adventure.")

start_game()

#Provide the player with an initial choice (explore a forest or enter a cave)
def make_choice():
    choice = input("Do you want to explore the forest or enter the cave? (type 'forest' or 'cave'): ")
    if choice.lower() == "forest":
        print("You venture into the forest and find a hidden treasure chest!")
    elif choice.lower() == "cave":
        print("You enter the cave and encounter a friendly dragon who gives you a magical sword!")
    else:
        print("Invalid choice. Please choose 'forest' or 'cave'.")
        make_choice()   
#Define the function forest_path() that describes the forest scenario
def forest_path():
    print("You walk down the left path and find yourself surrounded by tall trees and the sound of birds.")
    print("As you explore, you discover a hidden treasure chest filled with gold coins and jewels!")
    print("Congratulations! You have found the treasure and won the game!") 
    #Provide the player with choices (follow a river or climb a tree)
def forest_choices():
    choice = input("Do you want to follow the river or climb a tree? (type 'river' or 'tree'): ")
    if choice.lower() == "river":
        print("You follow the river and find a beautiful waterfall with a hidden cave behind it!")
    elif choice.lower() == "tree":
        print("You climb the tree and find a nest of magical birds that grant you a wish!")
    else:
        print("Invalid choice. Please choose 'river' or 'tree'.")
        forest_choices()
    #Use an if-else structure to handle player choices and provide different outcomes based on their decisions
def cave_path():
    print("You walk down the right path and find yourself in a dark cave with glowing crystals on the walls.")
    print("As you explore, you encounter a friendly dragon who offers you a magical sword!")
    print("Congratulations! You have received the magical sword and won the game!") 
    #Define the function cave_choices() that describes the cave scenario
def cave_choices():
    choice = input("Do you want to explore deeper into the cave or return to the forest? (type 'explore' or 'return'): ")
    if choice.lower() == "explore":
        print("You explore deeper into the cave and find a hidden chamber filled with ancient artifacts!")
    elif choice.lower() == "return":
        print("You return to the forest and find a hidden treasure chest filled with gold coins and jewels!")
    else:
        print("Invalid choice. Please choose 'explore' or 'return'.")
        cave_choices()  
        #Provide the player with choices (light a torch or proceed in the dark) 
def cave_dark_choices():
    choice = input("Do you want to light a torch or proceed in the dark? (type 'torch' or 'dark'): ")
    if choice.lower() == "torch":
        print("You light a torch and find a hidden passage that leads to a secret underground lake!")
    elif choice.lower() == "dark":
        print("You proceed in the dark and stumble upon a hidden trapdoor that leads to a secret underground lair!")
    else:
        print("Invalid choice. Please choose 'torch' or 'dark'.")
        cave_dark_choices() 
        #Use conditionals to determine the outcome
def main():
    start_game()
    make_choice()
    if choice.lower() == "forest":
        forest_path()
        forest_choices()
    elif choice.lower() == "cave":
        cave_path()
        cave_choices()
        cave_dark_choices()
        #Call start_game() to begin the adventure
if __name__ == "__main__":    main()    

