#26-12-26 3. 조건문(1)
'''
# not 연산자 조합하기
x= 10
u_20 = x<20
print("under_20:", u_20)
print("not_under_20",not u_20)


#조건문의 기본 사용
n= int(input("정수 입력>"))

if n > 0 :
    print("양수")

if n == 0:
    print("0")

if n < 0:
    print("음수")


#시간 출력하기
import datetime
now = datetime.datetime.now()

print(now.year,"년")
print(now.month,"월")
print(now.day,"일")
print(now.hour,"시")
print(now.minute,"분")
print(now.second,"초")


#날짜 시간을 format 사용하여 한줄로 출력
import datetime
now = datetime.datetime.now()

print("{}년 {}월 {}일 {}시 {}분 {}초".format(
    now.year,
    now.month,
    now.day,
    now.hour,
    now.minute,
    now.second
))


#오전 오후 구분
import datetime
now = datetime.datetime.now()

if now.hour < 12 :
    print("현재 시각은 {}시{}분으로 오전입니다".format(now.hour, now.minute))
if now.hour >= 12 :
    print("현재 시각은 {}시{}분으로 오후입니다".format(now.hour, now.minute))
    
#계절 구분
import datetime
now = datetime.datetime.now()

if 3 <= now.month <= 5 :
    print("봄")

if 6<= now.month <= 8 :
    print("여름")

if 9<= now.month <= 11 :
    print("가을")

if now.month==12 or 1 < now.month <=2  :
    print("겨울")
   
#홀수 짝수 구분
n= input("정수 입력>")
lc= n[-1]
ln= int(lc)

if ln % 2 == 0 :
    print("짝수")
if ln % 2 == 1 :
    print("홀수")


# in 문자열 연산자를 활용해 짝수 홀수 구분
n= input("정수입력>")
lc = n[-1]

if lc in "02468" :
    print("짝수")
if lc in "13579" :
    print("홀수")
  '''

