def rules(): 
    print('\nRULES\nHangman is a word guessing game.\nYou must pick letters from the alphabet and see whether or not it is present in the hidden word.')
    print('If you guess a letter correctly, it will show up in the word')
    print('If you do not, the man will be one step closer to being hanged - if this happens YOU LOSE')
    print("We have two modes; 'One-Player' and 'Two-Player'.")
#subroutine function which prints the rules
print('Hello! Welcome to Hangman')
print('Hope you enjoy my game!')
#outputs introduction
option=input('Would you like to learn the rules? y/n: ')
#creates new variable 'option'
#stores user input in variable
if option=='y':
    rules()
#selection which calls back function 

again='y'
while again=='y':
#while loop indefinite iteration
    mode=int(input('\nOne-Player or Two-Player? (enter either 1 or 2) '))
#creates new variable
#stores user input in variable 
    if mode==1:
#selection
         option=int(input('\nChoose an option 1)Foods 2)Places 3)Animals (Enter 1,2 or 3): '))
         from random import choice
#selection
         if option==1:
             word=choice(['potatoes','sandwiches','water','cabbage','steak','hotdogs','burrito'])
#array of words
         if option==2:
             word=choice(['paris','manchester','jamaica','argentina','berlin','mumbai','iceland','denmark'])
#list of words stored in  a variable
         if option==3:
             word=choice(['emu','ostrich','elephants','orangutan','tigershark','flamingo','chimpanzee','leopard','parrots'])
    if mode==2:
         word=input('\nEnter the word you want your friend to guess: ')
         print('\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n')
#print lots of new lines to hide the word entered
         print('Try to guess the word!')

    guessed=[]
#stores word in array
    tries=0
    y=0
    hmgrid=['''
    |        
    |         
    |        
    |        
    |
    |

    ''','''
    ___________
    |     
    |       
    |        
    |        
    |
    |

    ''','''
    ___________
    |/        
    |         
    |        
    |        
    |
    |\

    ''','''
    ___________
    |/        
    |         
    |        
    |        
    |
    |\_________

    ''','''
    ___________
    |/        |
    |         
    |        
    |        
    |
    |\_________
    ''','''
    ___________
    |/        |
    |         O
    |        
    |
    |        
    |\_________

    ''','''
    ___________
    |/        |
    |         O
    |         |
    |
    |         
    |\_________

    ''','''
    ___________
    |/        |
    |         O
    |        /|
    |         
    |
    |
    |\_________

    ''','''
    ___________
    |/        |
    |         O
    |        /|\       
    |         
    |
    |
    |\_________

    ''','''
    ___________
    |/        |
    |         O
    |        /|\       
    |        /
    |
    |
    |\_________
    ''','''
    ___________
    |/        |
    |         O
    |        /|\       
    |        / |
    |
    |
    |\_________
    ''']
    while tries<=10:
        spaces=''
        for x in word:
            if x in guessed:
                spaces=spaces+x
            else:
                spaces=spaces+' _'
        if spaces==word:
            print("\nYou've guess the word! ;",word,'Well Done!!!')
            break
        print('\nGuess a letter:\n ', spaces)
        letter=input()

        if letter in word:
            print('You guessed a letter correctly!')
            guessed.append(letter)
        else:
            print(hmgrid[y])
            tries=tries+1
            y=y+1
        if tries==11:
            print("Sorry, you've lost!\nThe word was","'",word,"'") 
    again=input('\nWould you like to play again? y/n; \n')
