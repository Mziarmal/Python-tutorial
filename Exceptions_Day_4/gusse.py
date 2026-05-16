secret_word = 'apple'
gusses = ''
start = 0
limit = 3

while gusses != secret_word:
    
    gusses = input('Enter your gusse: ')
    start += 1
    if limit == start:
        print(f'you lose, and your choices was {limit}')
        break
   
else:
    print('you win!')
