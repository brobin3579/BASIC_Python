'''
#리스트 연산자
la = [1,2,3]
lb = [4,5,6]
print("#리스트")
print("list_a = ", la)
print("list_b = ", lb)
print()

#기본 연산자
print("#리스트 기본 연산자")
print("list_a + list_b = ", la + lb)
print("list_a *3 =",la*3)
print()

#함수
print("#길이 구하기")
print("len(list_a) = ", len(la))

#리스트 요소 추가하기
la = [1,2,3]

print("리스트 뒤에 요소 추가")
la.append(4)
la.append(5)
print(la)

#리스트 중간에 요소 추가
print("리스트 중간에 요소 추가")
la.insert(0,10)
print(la)
'''

#리스트 요소 하나 제거하기
la = [0,1,2,3,4]

#del 키워드
del la[0]
print("del list_a[0] : ", la)

#pop()
la.pop(2)
print("pop(2) :", la)