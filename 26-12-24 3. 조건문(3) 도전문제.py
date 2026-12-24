#26-12-24 3. 조건문 도전 문제
#간단한 대화 프로그램
'''
import datetime
ip = input("입력 : ")
h= ["안녕", "반가워", "안녕하세요","하이"]
t= ["지금 몇시 몇분이야?"]
n= datetime.datetime.now()


if ip in h :
    print("안녕하세요 반가워요~!")
elif ip in t :
    print("지금은 {}시 {}분이야".format(n.hour, n.minute))
else :
    print(ip)

#나누어 떨어지는 숫자
n= int(input("정수 입력 : "))

if n % 2 != 0 :
    print("2로 나누어 떨어지는 수가 아님")
else :
    print("2로 나누어 떨어지는 수임")
if n % 3 != 0 :
    print("3로 나누어 떨어지는 수가 아님")
else :
    print("3로 나누어 떨어지는 수임")
if n % 4 != 0 :
    print("4로 나누어 떨어지는 수가 아님")
else :
    print("4로 나누어 떨어지는 수임")
if n % 5 != 0 :
    print("5로 나누어 떨어지는 수가 아님")
else :
    print("5로 나누어 떨어지는 수임") 
'''