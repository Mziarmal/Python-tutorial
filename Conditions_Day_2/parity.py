# ---------------- First Approach --------------

# x = int(input("What's is x? "))
# if x % 2 == 0:
#     print('Even')
# else:
#     print('Odd')

# ----------- Second Approach ----------

# def main():
#     x = int(input("What's is x? "))
#     if is_even(x):
#         print('Even')
#     else:
#         print('Odd')

# def is_even(n):
#     if n % 2 == 0:
#         return True
#     else:
#         return False
        
#  ------------------- Third Approach ----------------


# def main():
#     x = int(input("What's is x? "))
#     if is_even(x):
#         print('Even')
#     else:
#         print('Odd')

# def is_even(n):
#     return True if n % 2 == 0 else False
  
# main()

#  ------------ Fourth Approach ------------
#  More readabel approach then above you can use
def main():
x = int(input("What's is x? "))
if is_even(x):
    print("Even")
else:
    print("Odd")

def is_even(n):
    return n % 2 == 0

main()

