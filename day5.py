print('\nMY SECOND PROJECT')
print( '==NUMBER GUESSING GAME==')
import random
number=random.randint(1,50)
attempt=0
guess=None
while number!=guess:
    guess=int(input('enter choice='))
    attempt+=1
    if guess>number:
        print('TOO HIGH')
    elif guess<number:
        print('TOO LOW')
    else:
        print(guess,'SUCCESSFUL U WIN in ',attempt,"attempts")
        