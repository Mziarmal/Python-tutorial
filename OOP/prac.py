# class Light:
#     def __init__(self, on, off):
#         self.on = on
#         self.off = off
        
#     def __str__(self):
#         return f'{self.on} Yes, it is ON, and {self.off} Yes, it is off'
    
    
# def main():
#     light = get_light()
#     print(light)
    
    
# def get_light():
#     on = input('how is light: ')
#     off = input('how is light: ')
#     return Light(on, off)
    
# if __name__ == '__main__':
#     main()
# class Somthing:
#     def __init__(self, name, grade):
#         self.name  = name
#         self.grade = grade
        
#     def __str__(self):
#         return(f'Name: {self.name} and Grade: {self.grade}')
        
#     # def show(self):
#     #     print(f'Name: {self.name} and Grade: {self.grade}')
        
        
# somthing = Somthing('khan', 33)
# print(somthing)
# # somthing.show()



class A:
    def __init__(self, name, house):
        self.name = name
        self.house = house
        
        print(self.name)
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, name):
        self._name = name
        
a = A('khan', 'jan')
a.name = 'khan'
print(a.name)
