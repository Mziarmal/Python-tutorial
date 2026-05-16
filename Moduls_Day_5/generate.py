import random
# from random import *

# -------------- random.choice(seq) --------------
# coin = random.choice(['heads','tails'])
# coin = choice(['heads','tails'])
# print(coin)

# ------------- random.randint(a,b) -----------
# number = randint(1, 10)
# print(number)

# ------------- random.shuffel(x) ----------
cards = ['jack', 'queen', 'king']
random.shuffle(cards)
for card in cards:
    print(card)