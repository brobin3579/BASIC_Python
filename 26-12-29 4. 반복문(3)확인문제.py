#1
p = [
    {"name":"구름","age":5},
    {"name":"초코","age":3},
    {"name":"아지","age":1},
    {"name":"랑이","age":1},
]

print("#우리 동네 반려견")
#문제
for a in p :
    print(a["name"], a["age"],"살")

#2 numbers에 들어있는 숫자가 몇번 등장하는지 출력하는 코드
ns = [1,2,6,8,4,3,2,1,9,5,4,9,7,2,1,3,5,6,8,9,7,3,4,3]
counter = {}

#문제
#1 요소의 출현을 확인하는 코드
for num in ns : #ns안의 값을 하나씩 꺼내서 차례로 num에 담으며 반복
    counter[num] = 0 #counter의 num이라는 키에 0을 저장한다

#2해당 요소의 빈도를 확인하는 코드
for num in ns : #ns안의 값을 하나씩 꺼내어 차례로 num에 담으며 반복
    counter[num] +=1 #counter의 num키에 1씩 더한다
print(counter)

#3 type()함수를 이용해 문제 풀이
c= {
    "name" : "기사",
    "level" : "12",
    "items" : {
        "sword" : "불꽃의 검",
        "armor" : "풀 플레이트"
    },
    "skill" : ["베기", "강공", "극강공"],
}
#문제
for key in c:
    if type(c[key]) is dict :
        for 키 in c[key] :
            print(f"{키} : {c[key][키]}")
    elif type(c[key]) is list :
        for 요소 in c[key] :
            print(f"skill : {요소}")
    else :
        print(f"{key} : {c[key]}")

