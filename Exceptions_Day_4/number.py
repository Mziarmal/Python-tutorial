# try:
#     x = int(input('what is x ? '))
#     print(f'x is {x}')
# except ValueError:
#     print('x is not an integer')
    
# try:
#     x = int(input('what is x? '))
# except ValueError:
#     print('x is not an integer')
#     # if try block is not working it gives us NameError
# print(f'x is {x}')  

# try:
#     x = int(input('what is x? '))
# except ValueError:
#     print('x is not an integer')
# else:
#     print(f'x is {x}')

# while True:
#     try:
#         x = int(input('what is x? '))
#     except ValueError:
#         print('x is not an integer')
#     else:
#         break

# print(f'x is {x}')

#  ------------ First version ------------------
# def main():
#     x = get_int()
#     print(f'x is {x}')
    
# def get_int():
#     while True:
#         try:
#             x = int(input('what is x? '))
#         except ValueError:
#             print('x is not an integer')
#         else:
#             break
#     return x

# main()

#  ------------ Secod version ------------------

# def main():
#     x = get_int()
#     print(f'x is {x}')
    
# def get_int():
#     while True:
#         try:
                    # changes in this place
#             x = int(input('what is x? '))
#             return x
#         except ValueError:
#             print('x is not an integer')
       
# main()

#  ------------ Third version ------------------
# def main():
#     x = get_int()
#     print(f'x is {x}')
    
# def get_int():
#     while True:
#         try:
#             return int(input('what is x? '))
#         except ValueError:
#             print('x is not an integer')
# main()

#  ------------ Fourth version ------------------
# def main():
#     x = get_int()
#     print(f'x is {x}')
    
# def get_int():
#     while True:
#         try:
#             return int(input('what is x? '))
#         except ValueError:
#             pass
# main()

#  ------------ Fifth version ------------------

# def main():
#     x = get_int('what is x? ')
#     print(f'x is {x}')
    
# def get_int(prompt):
#     while True:
#         try:
#             return int(input(prompt))
#         except ValueError:
#             pass
# main()

# try:
#     # print(10/0)
#     n = input("enter a number: ")
#     print(n/0)
# except ZeroDivisionError:
#     print('You connot')

def list():
    list1 = []

        
    # for item in list1:
    #     if item in list1:
    #         print('yes list is full.')
    
    #     else:
    #         print('empty') 
    
    for item in list1:
        print('full')
        print(item)
        if not(item) in list1:
            print('empty')
list()
       
    