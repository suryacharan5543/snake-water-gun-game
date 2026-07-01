import random

choices = ["snake", "water", "gun"]
computer_choice = random.choice(choices)

youstr = input("Enter your choice (snake, water, gun): ")
dictionary = {"snake": 0, "water": 1, "gun": 2}
you = dictionary[youstr]
computer = dictionary[computer_choice]

print(f"Computer chose: {computer_choice}")
print(f"You chose: {youstr}")

if you == computer:
    print("It's a tie!")

else:
    if (you - computer == -1) or (you - computer == 2):
        print("You win!")
    else:
        print("Computer wins!")