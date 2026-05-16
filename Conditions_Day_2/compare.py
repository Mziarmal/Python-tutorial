x = int(input("what's x? "))
y = int(input("what's y? "))

#  --------------- first approach ----------------
# if x < y:
#     print('x is less then y')
# if x > y:
#     print('x is greater then y')
# else:
#     print('x is equal to y')
    
# ----- we should'nt used this condition-----
# if x = y:
#     print('x is equal to y')

# ---------------- second approach ---------------

# if x < y or x > y:
#     print('x is not equal to y')
# else:
#     print('x is equal to y')

#  ----------------- Third approach ---------------

# if x != y:
#     print('x is not equal to y')
# else:
#     print('x is equal to y')

if x == y:
    print('x is equal to y')
else: 
    print('x is not equal to y')