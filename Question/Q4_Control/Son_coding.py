print("[ Chapter 3 ]")
print("---------------------------------------------------------p.159 손코딩")
x=10
under_20=x<20   # under_20 = (x<20)
print("under_20:",under_20)
print("not under_20:",not under_20)







print("---------------------------------------------------------p.164 손코딩")
# number=int(input("정수 입력> "))
#  # 양수조건
# if number>0:
#     print("양수입니다!")
#  # 음수조건
# if number<0:
#     print("음수입니다!")
#  # 0조건
# if number==0:
#     print("0입니다!")
print("==========================================================p.165")
import datetime
now=datetime.datetime.now()
print(now.year,"년",now.month,"월",now.day,"일",now.hour,"시",now.minute,"분",now.second,"초")
print("{}년 {}월 {}일 {}시 {}분 {}초".format(now.year,now.month,now.day,now.hour,now.minute,now.second))
print(f"{now.year}년 {now.month}월 {now.day}일 {now.hour}시 {now.minute}분 {now.second}초")
print(f"{now}")
print("==================================================================")
if now.hour <12:
    print("현재시각은 {}시로, 오전입니다!".format(now.hour))
if now.hour>12:
    print(f"현재시각은 {now.hour}시 {now.minute}분으로, 오후입니다!")
if 3<=now.month<=5:
    print(f"이번 달은 {now.month}월로, 봄입니다!")
else:
    print("봄이 아닙니다!")
print()
print("==========================================================p.171")
#number=int(input("정수입력> "))
number=345
if number%2==0:
    print('짝수')
if number%2==1:
    print('홀수')
print()
print("==========================================================p.175 [마무리]")

# a=float(input("> 1번째 숫자: "))
# b=float(input("> 2번째 숫자: "))
a,b=10.0,100.0
print()
if a>b:
    print("처음 입력했던 {}가 {}보다 더 큽니다.".format(a,b))
if a<b:
    print(f"두번째로 입력했던 {b}가 {a}보다 더 큽니다.")
print()
print("==========================================================p.177")
print()
#number=int(input("정수입력> "))
number=7
if number%2==0:
    print("Even")
else:
    print("Odd")
print()
print("==========================================================p.181")
print()

#s=float(input("학점입력: "))
s=65.2
if s>=4.5:
    print("신")
elif s>=4.2:
    print("교수님의 사랑")
elif s>=3.5:
    print("현 체제의 수호자")
elif s>=2.8:
    print("일반인")
elif s>=2.3:
    print("소시민")
elif s>=1.75:
    print("등신")
elif s>=1:
    print("불가촉천민")
elif s>=0.5:
    print("자벌레")
elif s>0:
    print("플랑크톤")
elif s==0:
    print("혁명")
print()
print("==========================================================p.184")
print()
#num=int(input("정수입력> "))
num=5
if num>0:
    pass
else:
    pass
print()
print("==========================================================p.187 [마무리]")
print()
# x,y=10,2
# if x>4:
#     if y>2:
#         print(x*y)
#     else:
#         print(x+y)

# str_input=input("태어난 해를 입력해 주세요> ")
# birth_year=int(str_input)
birth_year=1987
if birth_year%12==0:
    print("원숭이 띠입니다.")
elif birth_year%12==1:
    print("닭 띠입니다.")
elif birth_year%12==2:
    print("개 띠입니다.")
elif birth_year%12==3:
    print("돼지 띠입니다.")
elif birth_year%12==4:
    print("쥐 띠입니다.")
elif birth_year%12==5:
    print("소 띠입니다.")
elif birth_year%12==6:
    print("호랑이 띠입니다.")
elif birth_year%12==7:
    print("토끼 띠입니다.")
elif birth_year%12==8:
    print("용 띠입니다.")
elif birth_year%12==9:
    print("뱀 띠입니다.")
elif birth_year%12==10:
    print("말 띠입니다.")
elif birth_year%12==11:
    print("양 띠입니다.")
print()
print("==========================================================p.188 [도전문제]")
print()

#aaa=input("입력: ")
aaa="손코딩5/8"
if "안녕" in aaa:
    print("네, 안녕하세요~")
elif "몇 시" in aaa:
    print(f"지금은 {now.hour}시 정도 됐어요.")
elif "몇시" in aaa:
    print(f"지금은 {now.hour}시 정도 됐어요.")   
else:
    print(aaa)

print()
print("==========================================================p.189 [도전문제]")
print()

n=int(input("정수를 입력해주세요: "))

if n%2==0:
    print(f"{n}은 2로 나누어 떨어지는 숫자입니다.")
else:
    print(f"{n}은 2로 나누어 떨어지는 숫자가 아닙니다.")
if n%3==0:
    print(f"{n}은 3으로 나누어 떨어지는 숫자입니다.")
else:
    print(f"{n}은 3으로 나누어 떨어지는 숫자가 아닙니다.")
if n%4==0:
    print(f"{n}은 4로 나누어 떨어지는 숫자입니다.")
else:
    print(f"{n}은 4로 나누어 떨어지는 숫자가 아닙니다.")
if n%5==0:
    print(f"{n}은 5로 나누어 떨어지는 숫자가 아닙니다.")
else:
    print(f"{n}은 5로 나누어 떨어지는 숫자가 아닙니다.")




