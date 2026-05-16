class Person:
    
    def __init__(self, name, grade, city):
        self.name = name
        self.grade = grade
        self.city = city
    
    def __str__(self):
        return f'Name: {self.name}, Grade: {self.grade}, City: {self.city}'
    
    
    @classmethod
    def get(cls):
        name = input('Name: ')
        grade = input('Grade: ')
        city = input('City: ')
        return cls(name, grade, city)
   
    
def main():
    person = Person.get()
    print(person)
    
if __name__ == '__main__':
    main()
    