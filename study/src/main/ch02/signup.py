from src.main.ch02.db import UserTable
from src.main.ch02.user import User

def 회원가입(username, password, email):
    if UserTable.findByUsername(username) is not None:
        print("이미 존재하는 사용자이름 입니다.")
        return

    newUser = User(username, password, email)
    UserTable.insertUser(newUser)
    pass

