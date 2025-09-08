# for i in range(5):
#     for j in range(i + 1):
#         print('*', end='')
#     print('')


for i in range(5):
    print('*' * (i + 1), end='\n')

while True:
    str = input("입력하세요: ")
    if str == 'q':
        break
    elif str == '1':
        print("1번 메뉴입니다")
    else:
        print("다시 입력하세요")