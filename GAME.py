import random
ch=['rock','paper','scissor']
comp=random.choice(ch)
player='' 
while player not in ch:
    player=input(('enter your choice:rock/paper/scissor:-')).lower()
print(f'computer chose {comp}player chose{player}')
if player==comp:
    print("it's a tie!!!!!!!")
elif player =='rock':
    if comp == 'peper':
        print(f'paper convers rock,computer wins')
    else:
        print('rock beats scissor player wins')
elif player =='paper':
    if comp =='scissor':
        print('computer wins scissor cuts paper')
    else:
        print ('paper covers rock player wins')

elif player =='scissor':
    if comp == 'rock':
        print('rock beat scissor comp win')
    else:
        print ('scissor cuts paper player wins')



