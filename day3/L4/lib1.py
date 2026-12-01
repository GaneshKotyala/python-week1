#random library
import random

i = 0
y = [1,2,3,4,5,6,7,8,9,10]
while i<=10 :
    coin = random.choice(["heads","tails"])
    x = random.randint(1,10)
    random.shuffle(y)
    print(coin,x,y)
    i += 1

#from random import choice -  we can use this if we need only choice from the random library 
# it can be used without the random key word like choice([1,2])

