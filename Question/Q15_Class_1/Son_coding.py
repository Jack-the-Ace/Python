print("============================================================================================== p.461 [손코딩]")

students=[
    {"name":"sam","kor":87,"math":98,"eng":88,"sci":95},
    {"name":"robin","kor":54,"math":100,"eng":97,"sci":76}
]
print("name","total","average",sep="\t")

for student in students:
    score_sum=student["kor"]+student["math"]\
        +student["eng"]+student["sci"]
    score_average=score_sum/4
    print(student["name"],score_sum,score_average,sep="\t")

print("============================================================================================== p.462 [손코딩]")

def create_student(name,kor,math,eng,sci):
    return {"N":name,"K":kor,"M":math,"E":eng,"S":sci}

students=[
    create_student("Yoon",1,2,3,4),create_student("Yeon",3,4,5,6,),create_student("Koo",5,6,7,8)
]
print("이름","총점","평균",sep="\t")
for student in students:
    score_sum=student["K"]+student["M"]+student["E"]+student["S"]
    score_average=score_sum/4
    print(student["N"],score_sum,score_average,sep='\t')

print("============================================================================================== p.464 [손코딩]")

def c_stu(name,kor,math,eng,sci):
    return{"N":name,"K":kor,"M":math,"E":eng,"S":sci}

def stu_sum(stu):
    return stu["K"]+stu["M"]+stu["E"]+stu["S"]
def stu_ave(stu):
    return stu_sum(stu)/4
def stu_str(stu):
    return "{}\t{}\t{}".format(stu["N"],stu_sum(stu),stu_ave(stu))

stus=[c_stu("amy",9,8,7,6),c_stu("ben",7,6,5,4),c_stu("cathy",5,4,3,2)]

print("이름","총점","평균",sep='\t')

for stu in stus:
    print(stu_str(stu))

print("============================================================================================== p.467 [--]")

class Student:
    def __init__(self, name, kor, math, eng, sci):
        self.N=name
        self.K=kor
        self.M=math
        self.E=eng
        self.S=sci

stus=[Student("aaa",1,1,1,1),Student("bbb",2,2,2,2),Student("ccc",3,3,3,3),Student("ddd",4,4,4,4)]

print(stus[0].N)
print(stus[0].K)
print(stus[0].M)
print(stus[0].E)
print(stus[0].S)

print(stus)

print("============================================================================================== p.469 [손코딩]")

class Stu:
    def __init__(self, name, kor, math, eng, sci):
        self.N=name
        self.K=kor
        self.M=math
        self.E=eng
        self.S=sci
    def sum(self):
        return self.K+self.M+self.E+self.S
    def ave(self):
        return round(self.sum()/4)
    def str(self):
        return f"{self.N}\t{self.sum()}\t{self.ave()}"

stus=[Stu("aaa",1,1,1,1),Stu("bbb",2,2,2,2),Stu("ccc",3,3,3,3),Stu("ddd",4,4,4,4)]

print("이름","총점","평균",sep='\t')
for stu in stus:
    print(stu.str())











