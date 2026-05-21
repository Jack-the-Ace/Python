#---------------------------------------- p.136
string_a="{}".format(10)
print(string_a)
print(type(string_a))

s,a,b=3000,4000,5000
format_a="{}만 원".format(b)
format_b="파이썬 열공하여 첫 연봉 {}만 원 만들기".format(b)
format_c="{:,} {:,} {:,}".format(s,a,b)
format_d="{} {} {}".format(1,"문자열",True)

print(format_a)
print(format_b)
print(format_c)
print(format_d)
#-------------------------------------------- p.137
output_a="{:d}".format(52)
output_b="{:5d}".format(52)
output_c="{:10d}".format(52)
output_d="{:05d}".format(52)
output_e="{:05d}".format(-52)

print(output_a)
print(output_b)
print(output_c)
print(output_d)
print(output_e)
#--------------------------------------------- p.138
print("----------------------------------------")
#------------------------------------------------------------
output_f="{:+d}".format(52)
output_g="{:+d}".format(-52)
output_h="{: d}".format(52)
output_i="{: d}".format(-52)

print(output_f)
print(output_g)
print(output_h)
print(output_i)
#--------------------------------------------------
print("----------------------------------------")
#------------------------------------------------- p.139
output_h="{:+5d}".format(52)
output_i="{:+5d}".format(-52)
output_j="{:=+5d}".format(52)
output_k="{:=+5d}".format(-52)
output_l="{:+05d}".format(52)
output_m="{:+05d}".format(-52)

print(output_h)
print(output_i)
print(output_j)
print(output_k)
print(output_l)
print(output_m)
#--------------------------------------------------
print("----------------------------------------")
#------------------------------------------------- p.140
a="{:f}".format(52.273)
b="{:15f}".format(52.273)
c="{:+15f}".format(52.273)
d="{:+015f}".format(52.273)

print(a)
print(b)
print(c)
print(d)

e="{:15.3f}".format(52.273)
f="{:15.2f}".format(52.273)
g="{:10.2f}".format(52.273)

print(e)
print(f)
print(g)
#--------------------------------------------------
print("----------------------------------------")
#------------------------------------------------- p.141
a=52.0
b="{:g}".format(a)
print(a)
print(b)
#--------------------------------------------------
print("----------------------------------------")
#------------------------------------------------- p.145
a="10#20#30#40#50".split("#")
print(a)
#--------------------------------------------------
print("----------------------------------------")
#------------------------------------------------- p.151
# a=input("> 1번째 숫자: ")
# b=input("> 2번째 숫자: ")
# print()
# print("{} + {} = {}".format(a,b,int(a)+int(b)))

string = "hello"
string.upper()
print("A지점: ",string)
print("B지점: ",string.upper())
#--------------------------------------------------
print("----------------------------------------")
#------------------------------------------------- p.152 (2장 도전문제)

# r=float(input("구의 반지름을 입력해주세요: "))
# pi=3.141592
# print("= 구의 부피는",(4/3)*pi*(r**3),"입니다.")
# print("= 구의 겉넓이는",4*pi*(r**2),"입니다.")

a=float(input("밑변의 길이를 입력해주세요: "))
b=float(input("높이의 길이를 입력해주세요: "))
c=float(((a**2)+(b**2))**(1/2))
print(f"= 빗변의 길이는 {c}입니다")


