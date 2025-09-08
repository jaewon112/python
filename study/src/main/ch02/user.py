
class User:
    def __init__(self, username, password, email):
        self.username = username
        self.password = password
        self.email = email

    def __str__(self):
        return f'{self.username} {self.email} {self.password}'

# user1 = User('test1', '1234', 'test1@gmail.com')
#
# print(user1)