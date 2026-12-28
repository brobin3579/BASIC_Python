'''점수를 입력받아 학점을 출력하는 프로그램을 만드세요.
## 조건

- `input()`과 `int()`로 점수를 입력받습니다.
- `if`, `elif`, `else`를 사용합니다.
- 0 미만이거나 100 초과면 학점 대신 "잘못된 점수입니다"를 출력합니다.
'''

s = int(input("점수 입력 >"))

if 100 >= s >= 95 :
    print("a+")
elif  s >=90 :
    print("a")
elif  s >=80 :
    print("b")
elif  s >=70 :
    print("c")
elif  s >=60 :
    print("d")
elif s >= 0 :
    print("f")
else :
    print("점수를 다시 입력해주세요")