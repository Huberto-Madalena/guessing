import random


top_of_range = input ("type a number: ")
guesses = 0

if (top_of_range.isdigit()):
#check whether a number was typed in
    top_of_range= int(top_of_range)
    #then it needs to be converted to a int
    
    
    if (top_of_range <= 0):
        print ("greater than zero, you dolt")
        quit()
else:
    print ("type in a number, you clod")
    quit()
    

random_num = random.randint(0, top_of_range)

while True:
    guesses +=1
    user_guess = input("make a guess: ")
    if user_guess.isdigit():
        user_guess = int(user_guess)
    else:
        print ("type in a number you clod")
        continue
            
              
    if (user_guess == random_num):
        print ("damnd")
        break
    else:
        print ("missed!")
    
        if (user_guess > random_num):
            print ("your guess is too high")
        
        if (user_guess < random_num):
            print ("your guess is too low")
    
        
print ("it took you " + str(guesses) + " guesses")