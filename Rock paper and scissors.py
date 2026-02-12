import random
islam = ['rock', 'paper', 'scissors']
play_again = 'yes'
while play_again == 'yes':
    computer_score = 0
    player_score = 0
    while player_score < 3 and computer_score < 3:
        player_choice=input('\n Choose rock, paper, or scissors:')

        while player_choice not in islam:
            print('Say a valid answer.')
            player_choice=input('rock, paper, scissors')
        computer_choice = random.choice(islam)
        print('The computer:', computer_choice)
        if computer_choice == player_choice:
            print('Tie!')
        elif (computer_choice == 'rock' and player_choice == 'paper') or (computer_choice == 'paper' and player_choice == 'scissors') or (computer_choice == 'scissors' and player_choice == 'rock'):
            player_score += 1 
            print('Score:\n', player_score, '-', computer_score)
        else:
            computer_score += 1
            print('Score:\n', player_score, '-', computer_score)
    if computer_score == 3:
            print("How'd you let a bot beat you")
    elif player_score ==3:
            print('Congrats... I guess')
    play_again = input('Play again? yes or no: ').lower()
    while play_again not in ['yes', 'no']:
        print('Say yes or no')
        play_again = input('Play again? yes or no: ').lower()
        
       
            

