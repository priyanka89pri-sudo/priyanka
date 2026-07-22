players=("priya","ranju","manu","anu","ash")
action=("truth","dare")
truthes=("wht made u smile today","what is ur fvrt memory","where do u feel safest","who is ur secret crush","wht ur grateful for")
dares=("sing a song","do 10 jumping jacks","dance for 20 sec","act like a chicken","draw ur own face in a sheat")
print("truth or dare game:")
import random
players=random.choice(players)
action=random.choice(action)
print("Hi",players,",your task is,")
if action=="truth":
    print("truth task:")
    print(random.choice(truthes))
else:
    print("dare task:")
    print(random.choice(dares))
    