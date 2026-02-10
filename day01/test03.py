def seperate():
  a = int(input('수 입력 :  '))
  if a % 2 ==0:
    print('짝수')
  else :
    print('홀수')  


# 두수를 더하는 함수 : addReturn
def addReturn(a,b):
  return a+b


# seperate()
sum = addReturn(3,5)
print("addReturn 결과 : " ,sum)
print("addReturn(11,13) 결과 : " ,addReturn(11,13))

# 1부터 num까지의 합을 계산하는  hap 함수 정의
def hap(num):
  h = 0
  for i in range(1,num+1):
    h += i
  return h  

print(hap(10))  # 1부터 10까지의 합 출력
print(hap(100)) # 1부터 100까지의 합 출력
###############

nums = [1, 1, 1, 2, 2, 3, 2, 3, 2, 3, 3, 3, 1]
def max_count(nums):
  counst_dic = {}
  for i in nums:           # { 1:5  , 2:4 , 3:5} 
    if i in counst_dic :
      counst_dic[i] += 1  
    else:
      counst_dic[i] = 1   

  return  counst_dic

counts = max_count(nums)
print(counts)  # {1: 4, 2: 4, 3: 5}

# counts dict에서 최대 value 출력
print(max(counts.values()))

for k, v in counts.items():
  print(k, ":", v ,'번')

# counts dict에서 최대 value의 키 출력

for k, v in counts.items():
  if v == max(counts.values()) :
    print(k)


