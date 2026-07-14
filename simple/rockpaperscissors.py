import random
print("=====================")
print("Rock Paper Scissors")
print("=====================")
print("1) ✊")
print("2) ✋")
print("3) ✌️")
player= int(input("Pick a number: "))
computer=random.randint(1,3)
if player==computer:
    print("It's a tie!")
elif player==1 and computer==3 or player==3 and computer ==2 or player==2 and computer==1:
    print("Player wins!")
elif computer==1 and player==3 or computer==3 and player ==2 or computer==2 and player==1:
    print("Computer wins!")
else:
    print("Invalid input")