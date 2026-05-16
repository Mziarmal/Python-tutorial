# class Student:
#     def __init__(self, name, grade):
#         self.name = name
#         self.grade = grade
#         print('Welcome to my first application')
#         print(f"Your name is {self.name}, and you are {self.grade}.")
        
    
# s1 = Student('matiullah', 1)

# def info():
#     name = input("Enter Your name: ")
#     grade = int(input('Enter grade: '))
    
#     result = []
#     result.append(name)
#     result.append(grade)
    
#     print(result)
    
# info()

# def main():
#     try:
#         s = square()
#         print(f"result is {s}")
#     except ValueError:
#         print('you can not to enter str instead of int')
# def square(n):
#     return n * n

# if __name__ == '__main__':
#     main()


a = int(input('enter a n: '))
b = int(input('B: '))

if b == 0:
    raise ValueError('Zeror division Error')
else:
    print(a/b)
