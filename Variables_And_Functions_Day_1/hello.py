# def hello(to='world'):
#     print("hello", to)
    
# without argument
# hello()
# name = input("what's your name? ")

# with argument
# hello(name)
# print(name)


# ------- -------- you can't like this -------------

# hello()
# name = input("what's your name? ")
# with argument
# hello(name)
# print(name)




# def hello(to='world'):
#     print("hello", to)

def main():
    name = input("what's your name? ")
    hello(name)
    
def hello(to):
    print("hello, ", to)
    
main()