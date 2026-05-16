import sys
class User:
    def __init__(self,name,grade):
        if not name:
            # sys.exit('Missing name')
            raise ValueError
        if not grade:
            sys.exit('Missing grade')
        self.name = name
        self.grade = grade
        print(f'Name: {self.name}, and Grade: {self.grade}')
        
        
U1 = User()