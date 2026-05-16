import random


# class Hat:
    
#     def __init__(self):
#         self.houses = ['gryfindor', 'slythrein', 'revenclow']
#     def sort(self, name):
#         # house = random.choice(self.houses)
#         print(name, 'is in', random.choice(self.houses))
    
    
# hat = Hat()
# hat.sort('mati')



# ----------------- version 2 ---------------------

class Hat:
   
    city = ['kabul', 'wardak', 'loger', 'khost']
    
    @classmethod
    def sort(cls, name):
        print(name, 'is in ', random.choice(cls.city))
        
Hat.sort('mati')
    