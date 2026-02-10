# pandas 이용해서
# 1. singer2.csv를 읽어서 유튜브 조회수가 300000 넘는 거 출력
import pandas as pd
df = pd.read_csv('day03\\singer2.csv', encoding='cp949', thousands=',')
# print(df)
print (df['유튜브 조회수'])
print(df[df['유튜브 조회수']>300000])

# 2. 1~10까지 합 출력
sum=0
for i in range(1, 11):
  sum += i
print('sum : ', sum)

# 3. 구구단 출력(2단~9단)
for i in range(2,10):
  print(i,'단')
  for j in range(1, 10):
    print(i,'*',j,'=',i*j)
  print()  


#4. 년도만 출력
import re
exam = "저는 92년에 태어났습니다. 88년에는 올림픽이 있었습니다. 지금은 2025년입니다."
ret = re.findall(r'\d+년',exam)
ret = re.findall(r'\d.+년', exam)
ret = re.findall(r'\d.+?년', exam)
print(ret)

# 5.  .으로 구문하여 문장 출력
d = 'I have a dog. I am not a girl. Yoi are not alone. I am happy'
ret5 = re.split('\.', d)
print(ret5)
ret5 = d.split('.')
print(ret5)

#6. mylist 에서 짝수만 출력
even_list =[]
mylist = [3, 5, 4, 9, 2, 8, 2, 1]
for i in mylist:
  if i % 2==0 :
    even_list.append(i)
print(even_list)    
# 리스트 함축 
even_list2 = [ i  for i in mylist if (i%2)==0 ]
print(even_list2)

# 7. animals 리스트에서 새가 저장되어 있는 위치(인덱스)를 저장하는 리스트 출력
animals_pos = []
animals = ['새', '코끼리', '강아지', '새', '강아지', '새']
# for i in range(len(animals)):    # len(animals) = 6
#   if animals[i] == '새' :
#     animals_pos.append(i)
# print(animals_pos)   
# 
for i, animal  in enumerate(animals) :
  if animal == '새':
    animals_pos.append(i)  
print(animals_pos) 

# 8. 문자열(한글우수)에서 무작위로 5번 문자 추출하여 새로운 변수 pw에 하나씩병함
import random
pw = str()
chars = '한글우수'
for _ in range(5):
  pw = pw + random.choice(chars)
print(pw)  

# survey.csv 위에서 5개 출력
df = pd.read_csv('day03\\survey.csv', encoding='cp949')
print(df.head())
# stress 평균
print(df.stress.mean())
# income 합계
print(df.income.sum())
# income 중앙값
print(df.income.median())
# describe()
print(df.describe())
print(df.income.describe())
print(df.sex.value_counts())

