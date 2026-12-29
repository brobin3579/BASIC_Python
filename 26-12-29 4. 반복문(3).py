# 딕셔너리를 선언
dict = {
    "name" : "7D mango",
    "type" : "fruit",
    "ingredient" : ["mango", "suger"],
    "origin" : "japan"
}
#출력
print("name:",dict["name"])
print("type:",dict["type"])
print("ingredient:",dict["ingredient"])
print("origin:",dict["origin"])
print()

# 값을 변경
dict["name"]="8D mango"

print(dict)

#딕셔너리 요소 추가
dict1 = {}

print("요소 추가 이전 : ", dict1)

dict1['name'] = "new n"
dict1['head'] = "new h"
dict1['body'] = "new b"

print("요소추가 이후 : ", dict1)

#딕셔너리 요소 삭제
dict2 = {
    "name" : "mango",
    "type" : "fruit"
}

print("요소 제거 전 : ", dict2)

del dict2["type"]

print("요소 제거 후 : ", dict2)

#키가 존재하는지 확인하고 값에 접근하기
d = {
    "name" : "mango",
    "type" : "fruit",
    "ingred" : ["mango", "suger"],
    "origin" : "japen",
}
key = input(">접근하고자 하는 키 : ")

if key in d :
    print(d[key])
else :
    print("잘못된 키 접근")

#키가 존재하지 않을 None을 출력하는지 확인
d1 = {
    "name" : "mango",
        "type" : "fruit",
        "ingred" : ["mango", "suger"],
        "origin" : "japen",
}

v = d1.get("존재하지 않는 키")
print("값: ", v)

if v == None :
    print("존재하지 않는 키에 접근했습니다")

# for 반복문과 딕셔너리
d2 = {
    "name" : "mango",
        "type" : "fruit",
        "ingred" : ["mango", "suger"],
        "origin" : "japen",
}

for key in d2 :
    print(key,":", d2[key])