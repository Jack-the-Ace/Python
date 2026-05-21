import pandas as pd

# csv 파일을 읽어와서 행렬 표형태(DataFrame이라고 부름)로 만들어줌
aa=pd.read_csv('Projects/files/scores.csv')
print(aa)
print()
print(aa.head())  # 상위 5개만 추출
print(aa.tail())  # 하위 5개만 추출
print(aa.head(n=2))  # 상위 2개만 추출
print(aa.shape)  # 행렬 모양 (개수 확인)
print("===============================================================================================================================")
# 국어성적만.. 확인
print(aa['국어'])
print("----------------------------------------------")
# 칸 제목들 확인
print(aa.columns)

# 데이터 분석에 필요한 기초 계산을 해줌 (집계 함수)
print("korean average:", aa["국어"].mean())  #국어 평균
print("english maximum:", aa['영어'].max())  #영어 최고값
print("----------------------------------------------")
#기초 계산들을 모두 해주는 기능 (평균, 최대값, 중위값.. 25% 해당값 들... 을 모두 알려줌)
print(aa.describe())
print("===============================================================================================================================")
# 특정 학생의 성적들 추출(특정 행(줄:row))
row=aa.loc[0]
print(row)
print()

rows=aa.loc[1:3]  # 1~3 까지
print(rows)
print()

rows=aa.loc[2:,['이름','수학']]
print(rows)
print()
print("===============================================================================================================================")
bb=pd.read_excel('Projects/files/student_scores.xlsx')
print(bb)
print()
print(bb.describe())
print()






