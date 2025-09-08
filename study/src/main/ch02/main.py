from src.main.ch02.signin import 로그인
from src.main.ch02.signup import 회원가입

if __name__ == '__main__':
    while True:
        print("[ 메뉴 선택 ]")
        print("1. 회원 가입")
        print("q. 프로그램 종료")
        selectedNumber = input("번호를 입력하세요 >> ")
        if selectedNumber == 'q':
            break
        elif selectedNumber == '1':
            username = input("사용자 이름: ")
            password = input("비밀번호: ")
            email = input("이메일: ")
            회원가입(username, password, email)
        elif selectedNumber == '2':
            username = input("사용자 이름: ")
            password = input("비밀번호: ")
            로그인(username,password)
        else:
            print("다시 입력하세요")
    pass
