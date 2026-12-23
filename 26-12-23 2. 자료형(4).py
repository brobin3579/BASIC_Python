#26-12-23 2. 자료형(4)
#format 함수로 숫자를 문자열로 변환하기

string_a = "{}".format(10)

print(string_a)
print(type(string_a))


#format함수의 다양한 형태
a= "{}만원".format(5000)
b= "파이썬 공부하여 연봉{}만 원 만들기".format(5000)
c= "{} {} {}".format(3000,4000,5000)
d= "{} {} {}".format(1, "문자열", True)

print(a)
print(b)
print(c)
print(d)


#정수를 특정 칸에 출력하기
a= "{:d}".format(53)

#특정칸에 출력
b= "{:5d}".format(53) #5칸
c= "{:10d}".format(53) #10칸
#빈칸을 0으로 채우기
d= "{:05d}".format(53) #양수
e= "{:05d}".format(-53) #음수

print(" # 기본")
print(a)

print("특정 칸에 출력하기")
print(b)
print(c)

print("빈 칸을 0으로 채우기")
print(d)
print(e)


#기호붙여 출력하기
a= "{:+d}".format(32)
b= "{:+d}".format(-32)
c= "{: d}".format(32)#양수 기호부분 공백
d= "{: d}".format(-32)# 음수 기호부분 공백

print(a)
print(b)
print(c)
print(d)


# 조합해보기
a= "{:+5d}".format(11)#기호 뒤로 밀기 : 양수
b= "{:+5d}".format(-11)# 기호 뒤로 밀기 : 음수
c= "{:=+5d}".format(11)# 기호 앞으로 밀기 : 양수
d= "{:=+5d}".format(-11)#기호 뒤로 밀기 : 음수
e= "{:+05d}".format(11)#0으로 채우기 : 양수
f= "{:+05d}".format(-11)#0으로 채우기 : 음수

print(a, b, c, d, e, f)


#다양한 형태의 부동 소수점 출력하기
a= "{:f}".format(32.333)
b= "{:15f}".format(32.333)#15칸 만들기
c= "{:+15f}".format(32.333)#15칸 + 부호 추가
d= "{:+015f}".format(32.333)#15칸 + 부호+ 0으로 채우기

print(a)
print(b)
print(c)
print(d)


#소수점 아래 자릿수 지정
a= "{:15.3f}".format(32.444)
b= "{:15.2f}".format(32.444)
c= "{:15.1f}".format(32.444)

print(a)
print(b)
print(c)


#의미 없는 소수점 제거하기
a= 52.0
b= "{:g}".format(a)

print(a)
print(b)


