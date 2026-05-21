# 문제7. 
# 프로그램 사용자로부터 세 개의 정수 num1, num2, num3를 순서대로 입력 받은 후에, 
# 다음 연산의 결과를 출력하는 프로그램을 작성해보자.(입력문은 세번 사용) 
# num1*num2+num3 
# 단, 입력 받은 세 개의 정수가 2,4,6이라면 다음의 형태로 출력을 해야 한다. 
# 2*4+6=14 

num1,num2,num3=input("정수1을 입력: "),input("정수2를 입력: "),input("정수3을 입력: ")
num4=int(num1)*int(num2)+int(num3)
num1,num2,num3=int(num1),int(num2),int(num3)
num4=num1*num2+num3
print("{}*{}+{}={}".format(num1,num2,num3,num4))

# num1 = int(input("정수1을 입력: "))
# num2 = int(input("정수2를 입력: "))
# num3 = int(input("정수3을 입력: "))
# num4 = num1 * num2 + num3
# print(f"{num1}*{num2}+{num3}={num4}")
