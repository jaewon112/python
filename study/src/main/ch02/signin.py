from src.main.ch02.db import UserTable


def 로그인(username, password):
    foundUser = UserTable.findByUsername(username)
    if foundUser is None:
        print("사용자 정보를 확인하세요")
        return
    if foundUser.password is not password:
        print("사용자 정보를 확인하세요")
        return
    print("로그인성공")