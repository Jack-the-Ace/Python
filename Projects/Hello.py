# print(100)
# print('Hello')

# #파이썬 파일에서는 값만 쓰면 출력 안됨.
# 10000

# input()
try:
    number_input_a = int(input("정수입력>"))

    print("원의 반지름:",number_input_a)
    print("원의 둘레:",2*3.14*number_input_a)
    print("원의 넓이:",3.14*number_input_a*number_input_a)

except:
    print("프로그램이 종료되었습니다.")
