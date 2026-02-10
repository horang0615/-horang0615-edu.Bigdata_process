# numpy - 수치데이터를 다루기 위한 라이브러리
# - 선형대수계산 등의 행렬연산에 사용
# - 다차원배열 자료구조인  ndarry 지원


# pandas - 데이터분석에서 자주 사용. 테이블형태를 다루는 라이브러리
# -1차원 자료구조 : Series
# -2차원 자료구조 : DataFrame
# -3차원 자료구조 : Panel

import numpy as np    # pip install numpy
a = np.array([[2,3,4],[5,2,1]])
print(a)
d = np.array([2,3,4,5,6,7])
print(d)
print('d.shape  : ',d.shape)
print('d.dtype  : ',d.dtype)
print(a.shape)
e= np.array([[1,2,3,4],[3,4,5,6]])
print('e.shape  : ',e.shape)
print('e.dtype  : ',e.dtype)

print(np.zeros((2,10)))
print(np.ones((2,10)))
print(np.arange(2,10)) # 2이상 10미만의 원소로 이루어진 1차원배열

print(np.zeros((2,2,5)))

# 1로 이루어진 2행 3열의 a 배열 생성
a = np.ones((2,3))
print(a)
b = np.transpose(a)  # 행과 열이 바뀜
print(b)

arr1 = np.array([[2,3,4],[6,7,8]])
arr2 = np.array([[12,13,14],[26,27,28]])
# 배열덧셈  ==>같은 자리의 원소끼리 덧셈
print(arr1 + arr2)
print(arr1 - arr2)
print(arr1 * arr2)
print(arr1 / arr2)

######
d_list =[[1,2,3,4,5],[2,3,4,5,6,7],[5,6,7,8,9,9]]
# d = np.array([[1,2,3,4,5],[2,3,4,5,6,7],[5,6,7,8,9,9]])  ==> 오류
print(d_list)
print(type(d_list))
print(d_list[:2])
# d_list[:2] = 0   ==>error
d_list[2] = 0
print(d_list[:2]) 
print("===========")

d_array = np.array([[1,2,3,4,5],[2,3,4,5,6],[5,6,7,8,9]])
d_array[:2] = 0
print(d_array)
print(np.arange(10))  # 0 1 2 3 4 5 6 7 8 9
arr4 = np.arange(10)+1  # 각 원소에 +1  => 1 2 3 4 5 6 7 8 9 10
print(arr4)
print(arr4[:5])
print(arr4[-3:])

