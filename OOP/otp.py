n1 = int(input('Enter n1: '))
op = input('Enter op: ')
n2 = int(input('Enter n2: '))

if op == '+':
    print(n1 + n2)
if op == '-':
    print(n1 - n2)
if op == '*':
    print(n1 * n2)
if op == '/':
    print(n1 / n2)
    
else:
    print('Invalid Operator')