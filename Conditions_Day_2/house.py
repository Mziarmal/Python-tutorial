# ------------ First version ------------

# name = input("what's your name? ")

# if name == 'mati':
#     print('nice')
# elif name == 'khan':
#     print('nice')
# elif name == 'jan':
#     print('nice')
# elif name == 'sami':
#     print('fine')
# else:
#     print('who?')
#  ------------ Second Version -----------

# name = input("what's your name? ")
# if name == 'mati' or name == 'khan' or name == 'jan':
#     print('nice')
# elif name == 'sami':
#     print('fine')
# else:
#     print('who?')

#  -------------- Third Version -----------
# -------- Use match ----------
#  -------- First Version of match ------
# name = input("what's your name? ")

# match name:
#     case 'mati':
#         print('nice')
#     case 'khan':
#         print('nice')
#     case 'jan':
#         print('nice')
#     case 'sami':
#         print('fine')
#     case _:
#         print('who?')

#  ---------- Fourth Version ------------
#  -------- Second Version of match -------
name = input("what's your name? ")
match name:
    case 'mati' | 'khan' | 'jan':
        print('nice')
    case 'sami':
        print('fine')
    case _:
        print('who?')