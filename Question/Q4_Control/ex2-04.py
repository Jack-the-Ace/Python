# 문제4. 
# 프로그램 사용자로부터 입력 받은 숫자에 해당하는 구구단을 출력하되, 역순으로 
# 출력하는 프로그램을 작성해 보자. 

dan=int(input("양의 정수 입력: "))
if dan>0:
    for n in range(9,0,-1):
        print(f"{dan} x {n} = {dan*n}")
else:
    print("양의 정수만 입력 가능합니다.")

























