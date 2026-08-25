import random

options = ['rock', 'paper', 'scissors']

random_choice = random.choice(options)
# print(random_choice)

user_choice = (input("Enter choice [rock,paper,scissors]: ")).strip().lower()

if user_choice == "rock":
    print("You chose: rock")
    if random_choice == 'rock':
        print(f"Computer chose {random_choice}. You Draw")
    elif random_choice == 'paper':
        print(f"Computer chose {random_choice}. You Lost")
    else:
        print(f"Computer chose {random_choice}. You Win")

elif user_choice == "paper":
    print("You chose: paper")
    if random_choice == 'rock':
        print(f"Computer chose {random_choice}. You Win")
    elif random_choice == 'paper':
        print(f"Computer chose {random_choice}. You Draw")
    else:
        print(f"Computer chose {random_choice}. You Lost")

elif user_choice == "scissors":
    print(f"You chose: scissors")
    if random_choice == 'rock':
        print(f"Computer chose {random_choice}. You Lost")
    elif random_choice == 'paper':
        print(f"Computer chose {random_choice}. You Win")
    else:
        print(f"Computer chose {random_choice}. You Draw")

else:
    print("Invalid option")