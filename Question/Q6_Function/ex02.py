# 문제2. 
# 섭씨(Celsius)온도를 입력하면 화씨(Fahrenheit)온도를 반환하는 cel_to_fah라는 
# 이름의 
# 함수와 그 반대로 화씨 온도를 입력하면 섭씨 온도를 반환하는 fah_to_cel라는 이름의 
# 함수를 정의하고 이 두 함수를 호출하는 예제를 완성해 보자. 참고로 섭씨와 화씨간의 
# 온동변환의 공식은 다음과 같다. 
# Fah=1.8*Cel+32

def cel_to_fah(cel):
    """섭씨를 화씨로 변환하는 함수"""
    fah = 1.8 * cel + 32
    return fah

def fah_to_cel(fah):
    """화씨를 섭씨로 변환하는 함수"""
    cel = (fah - 32) / 1.8
    return cel

# --- 함수 호출 및 테스트 예제 ---

# 1. 섭씨 -> 화씨 변환 테스트
test_cel = 25
result_fah = cel_to_fah(test_cel)
print(f"섭씨 {test_cel}도는 화씨 {result_fah:.1f}도입니다.")

# 2. 화씨 -> 섭씨 변환 테스트
test_fah = 77
result_cel = fah_to_cel(test_fah)
print(f"화씨 {test_fah}도는 섭씨 {result_cel:.1f}도입니다.")


































