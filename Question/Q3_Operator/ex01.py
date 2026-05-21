# 문제1. 
# 입력 받은 두 정수를 나누었을 때 얻게 되는 몫과 나머지를 출력하는 프로그램을 작성 
# 해보자. 예를 들어 7과 2가 입력되면 몫으로 3, 나머지는 1이 출력되어야 한다.

a=int(input("정수1: "))
b=int(input("정수2: "))
# print("몫:",a//b)
# print("나머지:",a%b)

# divmod를 사용하는 방식
quotient, remainder = divmod(a, b)
print(f"몫: {quotient}, 나머지: {remainder}")