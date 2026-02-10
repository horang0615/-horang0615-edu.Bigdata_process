# 1. 구구단 출력(2단 ~9단)
# 2단
# 2*1=2
for i in range(2,10):
  print(i , '단')
  for j in range(1,10):
    print(i, '*', j , '=', i*j)
  print()  

# 2. mylist 에서 짝수만 출력
mylist = [3,5,4,9,2,8,2,1]
# 1.
for i in mylist:
  if i%2 ==0 :
    print (i, end=' ')

# 2.
lst = []
for i in mylist:
  if i% 2 == 0 :
    lst.append(i)
print('\nlst : ', lst )  

#3.
lst3 = [ i for i in mylist  if i%2 ==0]
print('lst3 : ', lst3 ) 

#4. 19세 이상인 사람만 추출하여 리스트  adult 에 저장
# 위 3번 형식으로 구하기
people = [31, 53, 41, 19, 15, 18, 21, 13]
adult = [ i for i in people if (i>=19)]
print('adult : ', adult ) 

#5. 항목이 2인것만 추출하여  리스트 newlist 에 저장
mylist =[[1,2],[3,4,5],[6,7]]
newlist = [ x for x in mylist if len(x) ==2]
print('newlist : ', newlist ) 