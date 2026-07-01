def game(p1,p2):
    if p1 == p2:
        print("It's a tie!")

    if(p1 == "snake" and p2 == "water"):
        print("Player 1 wins!")
        return
    elif(p1 == "snake" and p2 == "gun"):
        print("Player 2 wins!")
        return
    if(p1 == "water" and p2 == "snake"):
        print("Player 2 wins!")
        return
    elif(p1 == "water" and p2 == "gun"):
        print("Player 1 wins!")
        return

    if(p1 == "gun" and p2 == "snake"):
        print("Player 1 wins!")
        return
    elif(p1 == "gun" and p2 == "water"):
        print("Player 2 wins!")
        return

    else:
        print("Invalid input! Please choose either snake, water, or gun.")

frequency = int(input("Enter the number of rounds you want to play: "))
for _ in range(frequency):
    player1 = input("Player 1, enter your choice (snake, water, gun): ")
    player2 = input("Player 2, enter your choice (snake, water, gun): ")
    game(player1, player2)