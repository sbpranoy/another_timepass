import random
def guess(x):
    low = 1
    high = x
    feedback = ''
    while feedback != 'correct':
        guess = random.randint(low, high)
        print(guess)
        feedback = input('if the number is lesser than the number in your mind,type less\nif its higher then type high\nif its correct then type correct:  ')
        if feedback == 'less':
            low = guess + 1
        elif feedback == 'high':
            high = guess - 1
    print('uffff finally i got it')

     
guess(100)     
            
        
