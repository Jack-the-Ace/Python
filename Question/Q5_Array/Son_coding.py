list_a=[1,2,3,'123',4,5,6]
print(list_a[3][1])
print("------------------------------------------------p.196 손코딩")
list_a,list_b=[1,2,3],[4,5,6]
print("#리스트")
print("list_a=",list_a)
print("list_b=",list_b)
print()
print("#리스트 기본 연산자")
print("list_a + list_b =",list_a+list_b)
print("list_a * 3 =",list_a*3)
print()
print("#길이 구하기")
print("len(list_a) =", len(list_a))
print("------------------------------------------------p.198 손코딩")
liat_a=[1,2,3]
print("#리스트 뒤에 요소 추가하기")
list_a.append(4)
list_a.append(5)
print(list_a)
print("#리스트 중간에 요소 추가하기")
list_a.insert(2,10)
print(list_a)
print("------------------------------------------------p.202 손코딩")
list_a=[4,3,1,"a",8,5,100]
print("#리스트의 요소 하나 제거하기")
del list_a[3:6]
print("del list_a[1]:",list_a)
list_a.pop(1)
print("pop(2):",list_a)
print("===================================================================")
numbers=[1,2,3,4,5,6,7,8]
print(numbers[0:5:2])
numbers=[1,2,3,4,5,6,7,8]
print(numbers[::-1])
numbers.remove(4)
print(numbers)
numbers.clear()
print(numbers)
list_e=[52,273,103,32,275,1,7]
list_e.sort()
print(list_e)
list_e.sort(reverse=True)
print(list_e)
print(273 not in list_e)
for i in range(10):
    print("d","g")
print("========================================================================p.209 손코딩")
array=[273,32,103,57,52]
for i in array:
    print(i)
for c in "안녕하세요":
    print("-",c*3)
print("========================================================================p.210 손코딩")
l=[[1,2,3],[4,5,6,7],[8,9]]
for i in l:
    print(i)
print("========================================================================p.211 손코딩")
for i in l:
    for i2 in i:
        print(i)
print("========================================================================p.213 마무리.1")
list_a=[0,1,2,3,4,5,6,7]
list_a.extend(list_a)
print(list_a)
list_a.append(10)
print(list_a)
list_a.insert(3,0)
print(list_a)
list_a.remove(3)
print(list_a)
list_a.pop(3)            
print(list_a)
list_a.clear()
print(list_a)
print("========================================================================p.214 마무리.2")
numbers=[273,103,5,32,65,9,72,800,99]
for number in numbers:
    if number>=100:
        print("- 100 이상의 수:",number)
print("========================================================================p.214 마무리.3")
for n in numbers:
    if n%2==0:
        print(n,"is even~!")
    elif n%2==1:
        print(n,"is odd~!")
print()
for n in numbers:
    print(n,"는",len(str(n)),"자릿수입니다.")
print("========================================================================p.215 마무리.4")
numbers=[1,2,3,4,5,6,7,8,9]
output=[[],[],[]]
for number in numbers:
    output[(number+0)%3].append(number)
print(output)
for number in numbers:
    output[(number+1)%3].append(number)
print(output)
for number in numbers:
    output[(number+2)%3].append(number)
print(output)
print("========================================================================p.215 마무리.5")
numbers=[1,2,3,4,5,6,7,8,9]
for i in range(0,len(numbers)//2):
    j=(i*2)+1
    print(f"i={i}, j={j}")
    numbers[j]=numbers[j]**2
print(numbers)
print("===============================================================================================")




