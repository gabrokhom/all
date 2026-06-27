import random
guess=0
number=random.randint(1,10)
while True:



    if guess==5:
        print('you loose 5 guesses')
        break

    answer=int(input('what is the number '))

    if number==answer:
        print('you guessed it!')
        guess=guess+1
        # str(print('you have',5-guess,'guesses left'))
        break


    elif number>=answer:
        print('go higher')
        guess=guess+1
        str(print('you have',5-guess,'guesses left'))

    elif number<=answer:
        print('go lower')
        guess=guess+1
        str(print('you have',5-guess,'guesses left'))