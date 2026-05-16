class Login:
    def __init__(self, name, password):
        if not name:
            raise ValueError('Missing name')
        
        self.name = name
        self.password = password
        
    def __str__(self):
        
        return(f'{self.name}, and {self.password}')
        
        
    @property
    def password(self):
        return self._password
    @password.setter
    def password(self, password):
        if password not in ['123','mati','afghan']:
            raise ValueError('Invalid password')
        self._password = password
   
def main():
    login1 = get_login()
    # login1.password = '1234'
    print(login1)
def get_login():
    name = input('Enter your name: ')
    passw = input('Enter your password: ')
    return Login(name, passw)


if __name__ == '__main__':
    main()