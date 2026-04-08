from colorama import Fore, Style, init
from collections import Counter
import os
import random

init()
os.system("cls")

# Transfering all the words to the list
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
words_path = os.path.join(BASE_DIR, "wordle-allowed-guesses.txt")

with open(words_path, "r") as f:
    words = [w.strip() for w in f if len(w.strip()) == 5]
    
    

# The View
print(Fore.BLUE + "=" * 42)
print(" WORDLE ".center(42, "="))
print("=" * 42, Style.RESET_ALL )
print("\n")
print(Fore.WHITE +" Guess The Word ".center(40, "-"))
print(" The Word Has 5 Letters".center(40, "-"))
print(" You Have 10 Attemptes ".center(40, "-"))
print("\n")
print(f"{Fore.GREEN}Green{Style.RESET_ALL}{Fore.WHITE} : Right Letter, Right Place".center(40, "-"), Style.RESET_ALL)
print(f"{Fore.YELLOW}Yellow{Style.RESET_ALL}{Fore.WHITE} : Right Letter, Wrong Place".center(40, "-"), Style.RESET_ALL)
print("\n")


# main variables
word = random.choice(words)
# word = "board"
guess = ""
attempt = 0
letters = list("abcdefghijklmnopqrstuvwxyz")



while guess != word and attempt < 10:
  text = ["-", "-", "-", "-", "-"]
  attempt += 1
  print(f" Attempt Number : {attempt} ".center(30, "-"))
  guess = input("Guess : ").lower().strip()
  
  
  if guess not in words:
    print("This is not A word")
    if attempt <= 1:
      attempt = 0
    elif attempt > 1:
      attempt -= 1
    continue


  for i in range(5):
    
    if guess[i] == word[i]:
      text[i] = Fore.GREEN + guess[i] + Style.RESET_ALL
    elif guess[i] in word:
      text[i] = Fore.YELLOW + guess[i] + Style.RESET_ALL
    else:
      if guess[i] in letters:
        letters.remove(guess[i])
        
        
        
  print("\n \n=========== The Remaining Letters ==========")
  print(letters)
  print("\n")
    
  print("".join(text))
    
  
if attempt > 10:
  print(f"You Lost The Word is {word}")
else:
  print(Fore.GREEN + f"CONGRATS The Word Is {guess}" + Style.RESET_ALL)
  



