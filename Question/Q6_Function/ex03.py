# 문제3. 
# 프로그램 사용자로부터 두개의 정수를 입력 받아서 구구단을 출력하는 프로그램을 작성해 
# 보자.  
# 예를 들어서 프로그램 사용자가 3과 5를 입력하면 3단,4단,5단이 출력되어야 하고, 2와 
# 6을 입력하면 2단,3단,4단,5단,6단이 출력되어야 한다. 
# 단 한가지 조건이 있다. 사용자는 두개의 숫자를 입력 할 때에 입력 순서에 
# 자유로워야한다. 즉, 3과5을 입력하건 5와 3을 입력하던 프로그램은 같은 결과를 
# 출력해야 한다. - 개발 절차 - 
# 두 개의 정수를 인자로 전달받아서 두 수 사이의 구구단을 출력하는 함수를 정의하고, 이 
# 함수를 호출하는 형태로 구현해 보자. 

def print_gugudan(num1, num2):
    """두 정수 사이의 구구단을 출력하는 함수"""
    # 사용자가 입력한 두 수 중 작은 수와 큰 수를 판별합니다.
    start = min(num1, num2)
    end = max(num1, num2)
    
    # 작은 수부터 큰 수까지 반복 (end + 1을 해야 end단까지 포함됨)
    for dan in range(start, end + 1):
        print(f"--- {dan}단 ---")
        for i in range(1, 10):
            print(f"{dan} x {i} = {dan * i}")
        print()  # 단과 단 사이 공백 라인 출력

# --- 프로그램 실행 및 함수 호출 ---

# 사용자로부터 두 정수 입력 받기
input_num1 = int(input("첫 번째 정수를 입력하세요: "))
input_num2 = int(input("두 번째 정수를 입력하세요: "))

# 함수 호출
print_gugudan(input_num1, input_num2)
#___________________________________________________________________________________________________________________________________

def print_gugudan(num1,num2):
    start=min(num1,num2)
    end=max(num1,num2)

    for dan in range(start,end+1):
        print(f"--------- {dan} 단 ----------")
        for i in range(1,10):
            print(f"{dan} x {i} = {dan*i}")

input_num1 = int(input("첫 번째 정수를 입력하세요: "))
input_num2 = int(input("두 번째 정수를 입력하세요: "))

print_gugudan(input_num1, input_num2)











