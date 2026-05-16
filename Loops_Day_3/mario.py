# print('#')
# print('#')
# print('#')

# for _ in range(3):
#     print('#')

#  -------------- height -------------

# def main():
#     number = get_number()
#     print_column(number)

# def get_number():
#     while True:
#         n = int(input('what is x? '))
#         if n > 0:
#             break
#     return n
    
# def print_column(height):
#     for _ in range(height):
#         print('#')
        
# main()

#  -------------- width -----------
# def main():
#     print_row(4)
    
# def print_row(width):
#     print('?' * width)
        
# main()

# ----------- square -----------------

# def main():
#     print_square(4)
        
# def print_square(size):
#     for i in range(size):
#         print('#' * size)
        # for j in range(size):
        #     print('#', end='')
        # print()
        
# main()

def main():
    print_square(3)
    
def print_square(size):
    for i in range(size):
        print_row(size)
        
def print_row(width):
    print('#' * width)

main()