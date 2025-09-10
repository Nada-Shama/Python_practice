import random

def randInt(min =0 , max=100):
    if max < 0:
        return False
    elif max< min:
        min,max = max,min
    randomNum = int(random.random() * (max - min) + min)
    return randomNum
    
    

print(randInt(1,50))
print(randInt(min=2))
print(randInt(max = 5000))