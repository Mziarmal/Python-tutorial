# students = ['matiullah', 'samiullah', 'kalimullah']
# print(students[0])
# print(students[1])
# print(students[2])

# for student in students:
#     print(student)

# for i in range(len(students)):
#     print(i + 1, students[i])


# ----- Dictionary -------------
# students = {
#     'mati':'khost',
#     'sami':'paktia',
#     'rahimullah':'kabul'
# }

# for student in students:
#     print(student, students[student], sep=', ')
# print(students['mati'])
# print(students['rahimullah'])
# print(students['sami'])


students = [
    {'name':'mati', 'city':'wardak', 'grade': 1},
    {'name':'khan', 'city':'khost', 'grade': 2},
    {'name':'jan', 'city':'kabul', 'grade': 3},
    {'name':'khalid', 'city':'kandahar', 'grade': 4},
    {'name':'ahmad', 'city':'paktia', 'grade': 5}
]

for student in students:
    print(student['name'], student['city'], student['grade'], sep=', ')

