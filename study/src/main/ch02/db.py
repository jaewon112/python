from src.main.ch02.signup import user_tb


class UserTable:

    users = []

    @classmethod
    def getUsers(cls):
        return cls.users

    @classmethod
    def insertUser(cls, user):
        cls.users.append(user)

    @classmethod
    def findByUsername(cls, username):
        for user in cls.users:
            if user.username == username:
                return user
        return None
