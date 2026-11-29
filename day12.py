# Local scope - Variable declare inside functions they called a local scope.They are seen by other code within the same block of code
# def drink_potion():
#     strength = 2 #local variable
#     print(strength)
# drink_potion()

# Global Scope- variable declare a outside a functions
# player = 10
# def drink_potion():
#     strength = 2 #local variable
#     print(player)
# drink_potion()

# Project day 12
import random

logo = r"""
  ________                                __  .__                                 ___.                 
 /  _____/ __ __   ____   ______ ______ _/  |_|  |__   ____     ____  __ __  _____\_ |__   ___________ 
/   \  ___|  |  \_/ __ \ /  ___//  ___/ \   __\  |  \_/ __ \   /    \|  |  \/     \| __ \_/ __ \_  __ \
\    \_\  \  |  /\  ___/ \___ \ \___ \   |  | |   Y  \  ___/  |   |  \  |  /  Y Y  \ \_\ \  ___/|  | \/
 \______  /____/  \___  >____  >____  >  |__| |___|  /\___  > |___|  /____/|__|_|  /___  /\___  >__|   
        \/            \/     \/     \/             \/     \/       \/            \/    \/     \/       
"""
print(logo)
print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

def random_value():
    number = random.randint(1,100)
    return number

def level_easy_hard():
   level = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
   if level == "easy":
      return 10
   else:
       return  5


def process():
   value = random_value()
   attempt = level_easy_hard()
   print(f"You have {attempt} attempts remaining to guess the number.")
   while attempt > 0 :
      guess = int(input("Make a Guess:"))
      attempt -= 1
      if guess  == value:
         print("You Win!")
         break
      elif guess > value:
         print("Too high")
      else:
         print("Too low.")
      if attempt > 0:
         print(f"Guess again.")
         print(f"You have {attempt} attempts remaining.")
      else:
         print("You've run out of guesses. Refresh the page to run again.")
         
process()
   


