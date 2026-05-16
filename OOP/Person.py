class Person:
    def __init__(self, name):
        if not name:
            raise ValueError('Missing name')
        self.name = name 

class Student(Person):
    def __init__(self, name, grade):
        super().__init__(name)
        self.grade = grade
        
    ...

class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject
        
    ...
    
person = Person('KHAN')
student = Student('MATI', 1)
teacher = Teacher('AHMAD','PYTHON')