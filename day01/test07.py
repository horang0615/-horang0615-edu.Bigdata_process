import codecs
import re

f = codecs.open('day01\\friends101.txt','r',encoding='utf-8')
script101 = f.read()

print(script101[:100])
#  Monica: 
monica = re.findall(r'Monica:.+', script101)  # .은 \n은 제외한 문자
print(monica[:3])
print('type monica :' ,type(monica))  # list 형태

# All: 대사 출력
all = re.findall(r'All:.+', script101)
print(all)
# All의 마지막 대사
print(all[-1])
print(len(all))
print('=============')
#출연진 만 출력
# actor = re.findall(r'[A-Z][a-z]+:',script101)
# print(actor)
patten = re.compile(r'[A-Z][a-z]+:')
actor = re.findall(patten,script101)
print(actor)
actor_set = set(actor)
print(actor_set)  # 중복없이 출연진만 출력

# : 빼고 출연진만  출력
character = []
for i in actor_set:
  ch = re.sub(":", '',i)                  #  : 빼기 
  character.append(ch)
character.sort()  # 정렬
print ('출연진 : ',character)
############

character2 = []
for i in actor_set:
    character2 +=[i[:-1]]      #  : 빼기 
 
character2.sort()  # 정렬
print ('출연진2 : ',character2)


