def print_3_times():
    print("hi")
    print("hi")
    print("hi")
print_3_times()

print()
print("=========================================================== p.276 [손코딩]")
print()

def print_n_times(value,n):
    for i in range(n):
        print(value)
print_n_times("안녕하세요.",3)

print()
print("=========================================================== p.278 [손코딩]")
print()

def print_n_times(n,*values):     # n 번 반복
    for i in range(n):            # values는 리스트처럼 활용
        for value in values:
            print(value)
        print("-"*7)
print_n_times(3,"a",4,True)

print()
print("=========================================================== p.279 [손코딩]")
print()

def print_n_times(value,n=2):   # n번 반복
    for i in range(n):
        print(value)
print_n_times("h",3)

print()
print("=========================================================== p.283 [손코딩]")
print()

def test(a,b=10,c=100):
    print(a+b+c)

test(5,4,3)
test(5,c=10)
print()
print("=========================================================== p.285~6 [손코딩]")
print()

# value=input("> ")
# print(value)

def return_test():
    print("aaaa")
    return
    print("bbbb")
return_test()

def return_test():
    return 100
value=return_test()
print(value)

def return_test():
    return
print(return_test())

print()
print("=========================================================== p.287~9 [손코딩]")
print()

def sum_all(start,end):        # 함수 선언
    output=0                   # 변수 선언
    for i in range(start,end+1):  # 반복문을 돌려 숫자 더하기
        output+=i          
    return output              # 리턴하기
print("0 to 100:",sum_all(0,100))
print("0 to 1000:",sum_all(0,1000))
print("50 to 100:",sum_all(50,100))
print("500 to 1000:",sum_all(500,1000))

print()

def sum_all(start=0, end=100, step=1):   # 함수 선언
    output=0                             # 변수 선언
    for i in range(start, end+1, step):  # 반복문을 돌려 숫자를 더하기
        output+=i         
    return output                        # 리턴합니다                
print("A.",sum_all(0,100,10))            # 함수 호출
print("B.",sum_all(end=100))
print("C.",sum_all(end=100,step=2))
print("..",sum_all())
print("..",sum_all(step=2))
print("..",sum_all(1,50,10))

print()
print("=========================================================== p.290 [마무리]")
print()

#f(x)=x
def f(x):
    return x
print(f(10))

#f(x)=2x+1
def f(x):
    return 2*x+1
print(f(10))

#f(x)=x²+2x+1
def f(x):
    return x**2+2*x+1
print(f(10))

print()

#def mul(*values):
#     output=1
#     for i in range(mul(a,b,c,d)):
#         output*=i
#     return a*b*c*d
# print(mul(5,7,9,10))

def mul(*values):
    output=1
    for value in values:
        output*=value
    return output
print(mul(5,7,9,10))

print()
print("================================== [ 05-2 ]===================================================")
print("============================================================================ p.293 [손코딩]")
def factorial(n):           # 함수 선언
    output=1                # 변수 선언
    for i in range(1,n+1):  # 반복문을 돌려 숫자를 더함
        output*=i           
    return output           # 리턴
print("1!:",factorial(1))
print("2!:",factorial(2))
print("3!:",factorial(3))
print("4!:",factorial(4))
print("5!:",factorial(5))

print()
print("=========================================================== p.294~5 [손코딩]")
print()

def factorial(n):               #함수선언
    if n==0:                    
        return 1
    else:
        return n*factorial(n-1)
print("1!:",factorial(1))
print("2!:",factorial(2))
print("3!:",factorial(3))
print("4!:",factorial(4))
print("5!:",factorial(5))
print("=====================================================================p.296~ 피보나치 수열")
print()
def fibonacci(n):
    if n==1:
        return 1
    if n==2:
        return 1
    else:
        return fibonacci(n-1)+fibonacci(n-2)
print("fibonacci(1):",fibonacci(1))
print("fibonacci(2):",fibonacci(2))
print("fibonacci(3):",fibonacci(3))
print("fibonacci(4):",fibonacci(4))
print("fibonacci(5):",fibonacci(5))
print("fibonacci(20):",fibonacci(20))
print()
counter=0
def fibonacci(n):
    print("fibonacci({})를 구합니다.".format(n))
    global counter
    counter+=1
    if n==1:
        return 1
    if n==2:
        return 1
    else:
        return fibonacci(n-1)+fibonacci(n-2)
fibonacci(12)
print("-----------------")
print("fibonacci(12) 계산할 때 함수를 호출한 횟수는 {}번입니다.".format(counter))

print()
print("=========================================================== p.301 [손코딩]")
print()

dictionary={1:1,2:1}
def fibonacci(n):
    if n in dictionary:
        return dictionary[n]
    else:
        output=fibonacci(n-1)+fibonacci(n-2)
        dictionary[n]=output
        return output

print("fibonacci(10):",fibonacci(10))
print("fibonacci(20):",fibonacci(20))
print("fibonacci(30):",fibonacci(30))
print("fibonacci(40):",fibonacci(40))
print("fibonacci(50):",fibonacci(50))
print("fibonacci(1010):",fibonacci(1010))

print()
print("=========================================================== p.304~5 [손코딩]")
print()

def flatten(data):
    output=[]
    for item in data:
        if type(item)==list:
            output+=flatten(item)
        else:
            output.append(item)
    return output
example=[[1,2,3],[4,[5,6]],7,[8,9]]
print("원본:",example)
print("변환:",flatten(example))

print()
print("=========================================================== p.315 [마무리]")
print()

앉힐수있는최소사람수=2
앉힐수있는최대사람수=10
전체사람의수=100
memo={}

def 문제(남은사람수,최소사람수):
    key=str([남은사람수,최소사람수])
    # 종료조건
    if key in memo:
        return memo[key]
    if 남은사람수<0:
        return 0      # 무효하니 0을 리턴
    if 남은사람수==0:
        return 1      # 유효하니 수를 세면 돼서 1을 리턴
    # 재귀처리
    count=0
    for i in range(최소사람수,앉힐수있는최대사람수+1):
        count+=문제(남은사람수-i,i)
    # 메모화 처리
    memo[key]=count
    # 종료
    return count
print(문제(전체사람의수,앉힐수있는최소사람수))

print()
print("=========================================================== p.318 [손코딩]")
print()
#그냥 연습
tuple_test=(10,20,30)
print(tuple_test[1:6])
print("----------------------------------------")
#리스트와 튜플의 특이한 사용
[a,b]=[10,20]
(c,d)=(10,20)
print("a:",a)
print("b:",b)
print("c:",c)
print("d:",d)
print("-----------------------------------------")

#괄호가 없는 튜플
tuple_test=10,20,30,40
print("#괄호가 없는 튜플의 값과 자료형 출력")
print("tuple_test:",tuple_test)
print("type(tuple_test)",type(tuple_test))
print()
#괄호가 없는 튜플 활용
a,b,c=10,20,30
print("#괄호가 없는 튜플을 활용한 할당")
print("a:",a)
print("b:",b)
print("c:",c)
print("---------------------------------------------")

def test():
    return(10,20)
a,b=test()
print("a:",a)
print("b:",b)

print()
print("=========================================================== p.322 [손코딩]")
print()

#매개변수로 받은 함수를 10번 호출하는 함수
def call_10_times(func):
    for i in range(10):
        func()

#간단한 출력하는 함수
def print_hello():
    print("안녕하세요")

#조합하기
call_10_times(print_hello)

















