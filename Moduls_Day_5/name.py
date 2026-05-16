import sys

# sys.argv[0] - it is the name of program
# sys.argv[1] - this is the cmd argument like name or etc that you enter
# try:
#     print('hello, my name is ', sys.argv[1])
# except IndexError:
#     print('too few arguments')
    #  ------------- 
# if len(sys.argv) < 2:
#     print('too few arguments')
# elif len(sys.argv) > 2:
#     print('too many arguments')
# else:
#     print('hello, my name is ', sys.argv[1])
# ------------------------------------------------
# if len(sys.argv) < 2:
#     print('too few arguments')
# elif len(sys.argv) > 2:
#     print('too many arguments')
# #  it gives us indexError
# print('hello, my name is ', sys.argv[1])
# --------------------------------------------

if len(sys.argv) < 2:
    sys.exit('too few arguments')
elif len(sys.argv) > 2:
    sys.exit('too many arguments')

print('hello, my name is ', sys.argv[1])