#26-12-24 3.조건문(2)
'''
#if조건문에 else구문을 추가해서 짝,홀 구분
n= int(input("정수입력>"))

if n % 2 == 0 :
    print("짝수")
else :
    print("홀수")


#계절 구하기
import datetime

n= datetime.datetime.now()
m= n.month

if 3 <= m <= 5 :
    print("spring")
elif 6<= m <=8 :
    print("summer")
elif 9 <= m <= 11 :
    print("autumn")
else :
    print("winter")

#학점 유머
s= float(input("학점 입력>"))

if s == 4.5 :
    print("goat")
elif  s >= 4.2 :
    print("love of P")
elif  s >= 3.5 :
    print("gurdian")
elif s >= 2.8 :
    print("human")
elif s >= 2.3 :
    print("new normal")
elif s >= 1.7 :
    print("gammer")
elif s >= 1.0 :
    print("like cow")
elif s >= 0.5 :
    print("bug")
else :
    print("damn")
  

#false로 변환되는 값
print("#조건문에 0 넣기")
if 0:
    print("0은 True로 변환됩니다")
else : 
    print("0은 False로 변환됩니다")
    print()

print("#조건문에 빈 문자열 넣기")
if "" :
    print("빈 문자열은 True로 변환됩니다")
else : 
    print("빈 문자열은 Fales로 변환됩니다")
      '''