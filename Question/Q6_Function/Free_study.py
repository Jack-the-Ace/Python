def show():
    print('aaa')

show()
print('hello')
show()
print("=================================================================================================================")
def show_name(name):
    print('welcom',name)
show_name('sam')
show_name('robin')

def asdfg(aaa):
    print('123',aaa,'321')
asdfg('vvvv')
asdfg('cccc')
print("=================================================================================================================")

def output(a,b):
    print(a,b,"dddd")
output(3,4)
output('g','h')
print()

def output(a=0,b='g'):
    print('ab',a,b)
output(0,'g')
output(3,4)
output(100,200)
output(1000) #b값은 기본값으로 지정
output()
output(b='h')
print("=================================================================================================================")
def cal_total(number_list):
    print('전달받은 값들의 총합은:',sum(number_list))

cal_total([10,20])
cal_total([10,20,30,40])
cal_total([10,20,30,40,50,60])
#이 함수는 반드시 리스트로 묶어서 값들을 전달해야만 함...
#cal_total(100,200,300) #error
print()
def show(LLLL):
    print(sum(LLLL))
show([1,2,3,4,5])
print("=================================================================================================================")
def nice(*values):
    print("전달받은 값들의 개수:",len(values))
    #개별값을 반복문으로 출력도 가능
    for v in values:
        print(v)

# 값 전달의 개수를 다르게 호출해보기
nice()
nice(10,20,30,40)
print()

def AAAA(*BBBB):
    print(BBBB)
    for c in BBBB:
        print(c)
print("==)")    
AAAA()
AAAA(1,2,3,4,5)
print("=================================================================================================================")
m=max(1,2,3,4,5)
print(m)
print()
def output(a=1):
    print("다시만든 output a:",a)
output(100)
output()
output("a")
# def max(a):
#     print('내가만든 max()함수',a)
print(max(40,10,3,4,2,6))
print("=================================================================================================================")
# min=1000
# print(min)
def aaa():
    return 10
print(aaa())
num=aaa()
print(num)

num2= aaa()
print(num2)
def bbb():
    print('hee')
    # return 'hello1'
s=bbb()
print(s)
print("=================================================================================================================")
def add(x,y):
    #return x+y
    z=x+y
    return z

num=add(3,5)
print(num)

num=add(30,50)
print(num)
print("=================================================================================================================")

def subtract(x,y):
    if(x>y):
        return x-y
    else:
        return y-x

num=subtract(3,5)
print(num)

num=subtract(5,3)
print(num)
print("=================================================================================================================")
def subtract(x,y=2):
    if (x>y):
        return x-y
    else:
        return y-x
nuce=subtract(6)
print(nuce)
print("=================================================================================================================")   
def aaa(b):
    print("aaa function",b)
    return  #리턴 옆에 값이 없어도 됨. 값 없이 돌아감
    print("Hello")
aaa(3)  
print("=================================================================================================================")  
def divide(a,b):
    if b==0:
        print("0으로 나눗셈은 할 수 없어요.")
        #더이상 함수 작업을 하지마!!!
        return
    print("나눗셈의 결과:",a/b)

divide(10,2) #O.K
divide(10,0) #조치가 없으면 에러
print()

#6.2 return 값이 없는 함수의 리턴을 받아보면?? None
def bbb():
    print("bbb function")

m=bbb()
print(m)  #None
print()

import random
#[예] 로또 번호 추천....
lotto=list(range(1,46))  # 1,2,3,4,.....,45
print(lotto)

# 로또번호 45개 중 6개를 랜덤하게 선택
nums=random.sample(lotto,6)
print(nums)
nums.sort()
print(nums)
















