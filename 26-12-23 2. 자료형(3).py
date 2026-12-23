#26-12-23 2.자료형(3)
#원의 둘레와 넓이 구하기

pi = 3.141592
r = 10

print("원주율 =",pi)
print("반지름 =",r)
print("원의 둘레 =",2*pi*r)
print("원의 넓이 =",pi*(r**2))

#입력 자료형 확인하기
str = input("입력>")

print("자료:",str)
print("자료형",type(str))

# int()함수 활용
str_a = input("입력>")
int_a = int(str_a)

str_b =input("입력>")
int_b = int(str_b)

print("문자형 자료", str_a+ str_b)
print("숫자 자료", int_a + int_b)


#int함수와 float함수 활용
a = int("52")
b = float("53.475 ")
print(type(a), a)
print(type(b), b)


#int 함수와 float 함수 조합하기
a = float(input("첫 숫자 :"))
b= float(input("둘 숫자 : "))

print("덧셈 :", a+b)
print("뺼셈 : ", a-b)
print("곱셈 : ", a*b)
print("나눗셈 : ", a/b)


#str함수를 사용해 숫자를 문자열로 변환하기

a= str(32)
b= str(34.224)

print(type(a), a)
print(type(b),b)


#inch단위를 cm 단위로 변경하기
raw = input("inch 값 입력 : ")

inch = int(raw)
cm = inch*2.54

print(inch, "inch는 cm 단위로", cm , "cmd입니다")

