# 문제4. 
# 사용자로부터 정수 3개를 입력받아서 정수 3개의 합, 평균을 구해서 출력하는 프로그램을 
# 작성하여 보자. 단, 평균은 소수점이하의 숫자도 출력되도록 한다. 

n1=int(input("정수1: "))
n2=int(input("정수2: "))
n3=int(input("정수3: "))
total=int(n1+n2+n3)
ave=float(total/3)

print(f"합: {total},   평균: {ave:.2f}")
