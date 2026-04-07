words=["apple","banana","cherry","date","elderberry","fig","grape","honeydew","kiwi","lemon","mango","nectarine","orange","pear","pineapple","plum","raspberry","strawberry","tangerine","watermelon"] #list of words to choose from

hangman_stages = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========""",
]

import random
def validate(g,gussed):
    return g not in gussed


word=random.choice(words)

print(word)

guess=['_']*len(word)
retry=7
gussed=[]
while '_' in guess and retry > 0:
    g = input("Enter a letter: ")
    if not validate(g,gussed):
        print("You already tried it")
        continue
    gussed.append(g)
    
    if g in word:
        for i in range(len(word)):
            if word[i] == g:
                guess[i] = g
        print(guess)
    else:
        retry -= 1
        wrong = 7 - retry
        print(f"Wrong guess. You have {retry} retries left.")
        print(hangman_stages[wrong - 1])
if retry == 0:
    print("You lost! The word was", word)
    print(hangman_stages[-1])
else:
    print("You won! The word was", word)

