#Reach to guess number which are we already selected.

target = 777
target_detect = True

while (target_detect):
    count = 0
    count += 1
    guess = int(input('Enter a guess number:'))
    if(guess == target):
        print('The number is',target,' is correct.')
        print('Qunatitiy of your guess is:',count)
        target_detect=False

    else:
        print('Did not catch the number!,TRY AGAIN:')


