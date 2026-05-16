score = int(input("Score: "))

# ----------- First Approach ---------------
# if score >= 90 and score <= 100:
#     print('Grade: A')
# elif score >= 80 and score < 90:
#     print('Grade: B')
# elif score >= 70 and score < 80:
#     print('Grade: B')
# elif score >= 60 and score < 70:
#     print('Grade: B')
# else:
#     print('Grade: F')

#  -------------- Second Approach -----------------

# if 90 <= score <= 100:
#     print('Grade: A')
# elif 80 <= score < 90:
#     print('Grade: B')
# elif 70 <= score < 80:
#     print('Grade: B')
# elif 60 <= score < 70:
#     print('Grade: B')
# else:
#     print('Grade: F')
    
#   ----------------- Third Approach ---------------
# ----- More readable approach ------

if score >= 90:
    print('Grade: A')
elif score >= 80:
    print('Grade: B')
elif score >= 70:
    print('Grade: C')
elif score >= 60:
    print('Grade: D')
else:
    print('Grade: F')
    
# ------------ We can't to write code like bellow -----

# if score >= 90:
#     print('Grade: A')
# if score >= 80:
#     print('Grade: B')
# if score >= 70:
#     print('Grade: C')
# if score >= 60:
#     print('Grade: D')
# else:
#     print('Grade: F')