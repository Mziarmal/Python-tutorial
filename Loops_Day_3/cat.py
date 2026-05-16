#  ----- First Version -------

# print('meow')
# print('meow')
# print('meow')

# ----------- Second Version ----------

# i = 3
# while i != 0:
#     print('meow')
#     i = i - 1


# i = 0 
# while i < 3:
#     print('meow')
#     i = i + 1

# i = 0
# while i < 3:
#     print('meow')
#     i += 1

# ------------ For loop ------------
# for i in [0,1,2]:
#     print('meow',i)

# for i in range(3):
#     print('meow',i)

# for _ in range(3):
#     print('meow')

# print('meow\n' * 3, end='')

# while True:
#     n = int(input("what's n? "))
#     if n > 0:
#         break
    
# for _ in range(n):
#     print('meow')

# ------------ meow function ----------

# def main():
#     meow(10)
    
# def meow(n):
#     for _ in range(n):
#         print('meow')
        
# main()

# ----------- Hello Function ----------

# def main():
#     number = get_number()
#     hello(number)
    
# def get_number():
#     while True:
#         n = int(input("What's n? "))
#         if n > 0:
#             break
#     return n
    
# def hello(n):
#     for _ in range(n):
#         print('hello')

# main()

def main():
    number = get_number()
    hi(number)
    
def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            break
    return n

def hi(n):
    for _ in range(n):
        print('hi')
   
    
main()