
#Create a program to play rock, paper, and scissors. 
# Use a random module to select from the given options Check whether the random 
# guess matches the user’s answer

import random

x = input("Enter rock, paper, or scissors: ")

a = ["rock", "paper", "scissors"]



y = random.choice(a)

if(x == y):
    print("Both match!")

else:
    print("Both do not match! ")