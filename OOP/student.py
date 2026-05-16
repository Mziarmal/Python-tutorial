# name = input("Name? ")
# house = input("House? ")
# print(f'Name: {name}, House:{house}')

#  --------------- second approach ----------------
# def main():
#     name = get_name()
#     house = get_house()
#     print(f'Name: {name}, House:{house}')
    
# def get_name():
#     name = input("Name: ")
#     return name

# def get_house():
#     house = input("House: ")
#     return house

# if __name__ == '__main__':
#     main()

# ------------ Third version --------------------

# def main():
#     # name, house = get_student()
#     # print(f'Name: {name}, House:{house}')
    
#     studnet = get_student()
#     if studnet[0] == 'khan':
#         studnet[1] = 'alijankhil'
#     print(f"Name: {studnet[0]}, House: {studnet[1]}")
  
        
# def get_student():
#     name = input("Name: ")
#     house = input("House: ")
#     return [name, house]

# if __name__ == '__main__':
#     main()

#  --------------- Fourth approach ---------------


# def main():
#     student = get_student()
#     print(f"Name: {student['Name']}, House: {student['House']}")
    
# def get_student():
#     student = {}
#     student['Name'] = input("Name: ")
#     student['House'] = input("House: ")
#     return student

# if __name__ == '__main__':
#     main()
    
    # ------------- fifth version -------------
# def main():
#     student = get_student()
#     if student['Name'] == 'matiullah':
#         student['House'] = 'hakimkhil'
#     print(f"Name: {student['Name']}, House: {student['House']}")
   
# def get_student():
#     name = input("Name: ")
#     house = input("House: ")
#     return {'Name': name, 'House':house}
    
    
# if __name__ == '__main__':
#     main()


# class Student:
#     def __init__(self):
#         self.name = input('Name:') 
#         self.house = input('House:') 
        
#         print(f"Name: {self.name}, House: {self.house}")
        
    
# student_1 = Student()
# --------------- six version ---------------
# class Student:
#     ...
    
# def main():
#     student = get_student()
#     print(f'Name: {student.name}, House: {student.house}')
# def get_student():
#     student = Student()
#     student.name = input("Name: ")
#     student.house = input("House: ")
#     return student

    
# if __name__ == '__main__':
#     main()

class Student:
    def __init__(self, name, house):
        if not name:
            raise ValueError('missing name')
        
        self.name = name 
        self.house = house
    
    def __str__(self):
        return f'Name: {self.name}, House: {self.house}'
    
    
    # Getter
    @property
    def house(self):
        return self._house
    
    #Setter
    @house.setter
    def house(self, house):
        if house not in ['hakimkhil', 'ormer', 'hajika']:
            raise ValueError('Invalid house')
        self._house = house
        
def main():
    student = get_student()
    student.house = 'bador' # Override the instance veriable
    print(student)
    
    
def get_student():
    name = input("Name: ")
    house = input("House: ")
    return Student(name, house)
   

    
if __name__ == '__main__':
    main()


# class Student:
#     # def __init__(self):
#     #     # self.name = name
#     #     # self.house = house
     
#     def main(self):
#         print("------------- Starting....")
#         print("1.start")
#         print("2.exit")
#         print(end='')
#         choose = input("choose an option(1-2): ")
        
#         if choose == '1':
#             student = self.get_student()
#             print(f"Name is : {student[0]}, House is {student[1]}")
            
#         elif choose == '2':
#             exit("bye bye")
        
#     def get_student(self):
#             name = input("name: ")
#             house = input("House: ")
#             return (name,house)
            
        
# s1 = Student()
# s1.main()

    