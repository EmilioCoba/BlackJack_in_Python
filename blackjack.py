import random
import time

cards=[11,2,3,4,5,6,7,8,9,10,10,10,10]

# Starting the game by dealing 2 cards to the player and 1 card to the computer
def initialize_game(player,computer):
    player.append(random.choice(cards))
    player.append(random.choice(cards))
    computer.append(random.choice(cards))
    print(f"Your cards are :{player} total {sum(player)}")
    print(f"Computers cards are :{computer} total {sum(computer)}")


# Main game logic for hitting and standing
def game(player,computer):
    decision=input(f"Do you want to hit or stand on {sum(player)}? ").lower()
    while sum(player)<21 and decision=="hit":

        player.append(random.choice(cards))
        while sum(player)>21 and 11 in player:
            player[player.index(11)]=1
            
        if(sum(player)<21):
            decision=input(f"Your cards are :{player}. Do you want to hit or stand on {sum(player)}? ")
        elif sum(player)==21:
            print(f"Your cards are :{player} total {sum(player)}. BlackJack")
        else:
            print(f"Your cards are :{player} total {sum(player)}. You got burnt!")
    
    while sum(computer)<=17:
        computer.append(random.choice(cards))
        time.sleep(1)
        while sum(computer)>21 and 11 in computer:
            computer[computer.index(11)]=1
        
        time.sleep(1)
        if sum(computer)<17:
            print(f"Computer cards are :{computer} total {sum(computer)} and computer is hitting!")
    if sum(computer)>21:
        print(f"Computer cards are :{computer} total {sum(computer)} and computer got burnt.")
    elif sum(computer)==21:
        print(f"Computer cards are :{computer} total {sum(computer)} and computer has BlackJack.")
    else:
        print(f"Computer cards are :{computer} total {sum(computer)} and computer is standing.")


# Determine the winner
    time.sleep(1)
    if sum(player) > 21 and sum(computer) > 21:
        print(f"Your cards are {player} total {sum(player)} and computer cards are {computer} total {sum(computer)}. Both got burnt! Draw")
    elif sum(player) > 21 and sum(computer) <= 21:
        print(f"Your cards are {player} total {sum(player)} and computer cards are {computer} total {sum(computer)}. You got burnt you lose!")
    elif sum(computer) > 21 and sum(player) <= 21:
        print(f"Your cards are {player} total {sum(player)} and computer cards are {computer} total {sum(computer)}. Computer got burnt you win!")
    elif sum(player) == sum(computer):
        print(f"Your cards are {player} total {sum(player)} and computer cards are {computer} total {sum(computer)}. Draw")
    elif sum(player) > sum(computer):
        print(f"Your cards are {player} total {sum(player)} and computer cards are {computer} total {sum(computer)}. You Win!")
    else:
        print(f"Your cards are {player} total {sum(player)} and computer cards are {computer} total {sum(computer)}. You Lose!")


# Replay loop   
def blackjack():
    addiction=True
    while addiction:
        player=[]
        computer=[]
        initialize_game(player,computer)
        game(player,computer)
        
        choice=input("Thank you for the game. Do you want to play again? Type 'yes' or 'no': ")
        while choice!="yes" and choice!="no":
            choice=input("Invalid answer!\nThank you for the game. Do you want to play again? Type 'yes' or 'no': ").lower()
        if choice=="yes":
            print("\n"*50)
        
        elif choice=="no":
            print("Thank you for playing.\nGoodBye!")
            addiction=False

        

blackjack()