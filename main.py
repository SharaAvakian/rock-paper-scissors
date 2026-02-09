import random
game_list = ["Rock","Paper","Scissors"]
player_input = input("Chose Rock, Paper or Scissors:\n>")
NPC_Choice = random.choice(game_list)

if player_input == NPC_Choice:
    print("its a draw, Lets restart, press enter to continue...")

if player_input == "Rock" and NPC_Choice == "Scissors":
    print("PC chose Scissors, you win!")
elif player_input == "Rock" and NPC_Choice == "Paper":
    input("PC chose Paper \n You LOse,, Lets restart, press enter to continue...")
elif player_input == "Paper" and NPC_Choice == "Scissors":
    input("PC chose Scissors \n You LOse,, Lets restart, press enter to continue...")
elif player_input == "Scissors" and NPC_Choice == "Paper":
    print("PC chose Paper \nYou win!")
elif player_input == "Scissors" and NPC_Choice == "Rock":
    input("PC chose Rock\nYou LOse,, Lets restart, press enter to continue...")
elif player_input == "Paper" and NPC_Choice == "Rock":
    print("PC chose Rock\nYou win!")
