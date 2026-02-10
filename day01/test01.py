print('Hello')
a = 0
print(a)
print(type(a))
b = 'Hello World'
print(b)
print(type(b))
c = "'안녕하세요'"
print(c)
d= "\'안녕하세요!!!\'"
print(d)
print(b+c)
print(2*3)
print('2'*3)
print(c*3)
print("="*10)
print(b) 
print(b[0])
print(b[-1])    # 마이너스는 뒤에서 부터
e = '안녕하세요'
print(e[0:2])
print(e[1:3])
print(e[0:5:2])   # 2 는 스텝의미
print(e[:])   # 처음부터 끝까지

# list  ==> []
l = list()
print(l, type(l))
lst = [1,2,3]
print(lst, type(lst))
l = [1,2,3,4,5,6,7,8,9,10,55]
print(l, type(l))
# l 의 첫번째 값 출력
print(l[0])
# l 의 길이 출력
print('길이 :', len(l))
# l 리스트의 마지막 값 출력 
print(l[-1])
print('마지막을 len  이용 : ',l[len(l)-1])
# l 리스트의 첫번째 값을 99 수정
l[0] = 99
print(l)
l[1] = [1,2,3]   # 리스트 형태로 수정
print(l)
l[2] ='문자'
print(l)
l.append(999)  # 마지막에 추가
print(l)
l.remove(5)
print(l)

# tuple  ===>()
t = tuple()
print(t,type(t))
t1 = (1,2,3)
print(t1,type(t1))
print(t1[0], t1[0:2])
print(t1+t1)
# t1 의 첫번째를 5로 수정
# t1[0] = 5  오류발생 ==> 수정안됨
print(t1)

# dict  ===> {}
d1 = dict()
print(d1, type(d1))
d = {
  'a' : 1,
  'b' : 2,
  'c' : 3,
  'd' : 4
}
print(d, type(d))
print(d['a'])
d['d'] = 33
print(d)
print(d['d'])
d1 = d.keys()
print("keys() : ", d1)

dd1 = d.keys
print("keys : ", dd1)

d2 = d.values()
print("values() : ", d2)
dd2 = d.values
print("values : ", dd2)