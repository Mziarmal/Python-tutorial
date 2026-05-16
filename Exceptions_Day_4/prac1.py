def main():
    x = get_int('what is x? ')
    print(f'x is {x}')
def get_int(prompt):
    while True:
        try:
            # return perform two task one is return a value of something and another break something.
            return int(input(prompt))
            # print(f'x is {x}')
        except ValueError:
            # print('x is not an integer')
            pass
        
main()