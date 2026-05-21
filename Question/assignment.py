# 문제. 학생들의 성적이 저장된 scores.csv 파일을 이용한 성적 통계 프로그램을 만들어보시오. 

# 과제 요구사항 
# 1. CSV 파일 읽기 : open() 함수를 사용하여 scores.csv 파일을 읽으시오.

# 과목별 점수를 담을 빈 리스트 생성
kor_scores = []
eng_scores = []
math_scores = []

# 학생별 총점/평균 결과를 담을 리스트 (선택 과제용)
student_results = []

# 1. CSV 파일 읽기
with open("scores.csv", "r", encoding="utf-8") as file:
    lines = file.readlines()
    
    # 첫 줄(헤더: 이름,국어,영어,수학) 제외하고 데이터 반복 처리
    for line in lines[1:]:
        # 공백 제거 및 쉼표 기준으로 데이터 분리
        data = line.strip().split(",")
        
        name = data[0]
        kor = int(data[1])   # 숫자로 변환 (int)
        eng = int(data[2])   # 숫자로 변환 (int)
        math = int(data[3])  # 숫자로 변환 (int)
        
        # 과목별 리스트에 점수 추가
        kor_scores.append(kor)
        eng_scores.append(eng)
        math_scores.append(math)
        
# 2. 데이터 처리 : 각 과목(국어, 영어, 수학)에 대해 다음을 계산하시오. 

subjects = ["국어", "영어", "수학"]
score_lists = [kor_scores, eng_scores, math_scores]

# 3. 결과 출력 : 각 과목별 통계 결과를 콘솔에 보기 좋게 출력하시오.
# 평균 점수 
# 최고 점수 
# 최저 점수

print("[과목별 통계]")
for sub, scores in zip(subjects, score_lists):
    sub_avg = sum(scores) / len(scores)  # 평균 = 합계 / 개수
    sub_max = max(scores)                # 최고점
    sub_min = min(scores)                # 최저점
    print(f"{sub} - 평균: {sub_avg:.1f}, 최고점: {sub_max}, 최저점: {sub_min}")

























