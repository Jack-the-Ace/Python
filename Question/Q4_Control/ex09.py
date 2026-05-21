# 문제9.  
# 사용자로부터 정수 3개를 입력받아 아래를 수행하세요. 
# 1. 세 수 중 가장 큰 값 출력 
# 2. 세 수의 평균 계산 
# 3. 평균이 70 이상이면 "통과", 아니면 "불합격" 출력 
# 4. 평균이 정수인지 실수인지 판단하여 "정수 평균" 또는 "실수 평균" 출력 
# (힌트: float은 소수점 아래가 있어요. 즉. 나눗셈의 나머지값이 있어요.  ) 

n1=int(input("정수1: "))
n2=int(input("정수2: "))
n3=int(input("정수3: "))
average=(n1+n2+n3)/3

print("가장 큰 값:",max(n1,n2,n3))

if average>=70:
    print("통과!")
else:
    print("불합격ㅠㅜ")

if (n1+n2+n3)%3==0:
    print("정수 평균:",int(average))
else:
    print("실수 평균:",float(average))


# n1 = int(input("정수1: "))
# n2 = int(input("정수2: "))
# n3 = int(input("정수3: "))
# average = (n1 + n2 + n3) / 3

# # 1. 가장 큰 값 출력
# print("가장 큰 값:", max(n1, n2, n3))

# # 2, 3. 평균 합격 여부 출력
# if average >= 70:
#     print("통과")
# else:
#     print("불합격")

# # 4. 정수/실수 평균 판단 및 출력
# if average.is_integer():  # 소수점 아래가 0인지 확인하는 파이썬 내장 메서드
#     print(f"정수 평균 (값: {int(average)})")
# else:
#     print(f"실수 평균 (값: {average:.2f})")  # 소수점 둘째 자리까지 출력


