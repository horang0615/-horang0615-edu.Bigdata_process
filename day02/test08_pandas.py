import pandas as pd

df = pd.read_csv('day02\\apt_201910.csv',encoding='cp949',thousands=',')
print(len(df))
print(df.shape)   # (42758, 12)
print(df.head())  # 위에서  5개
print(df.tail())
print('------------')

print(type(df))
# 면적만 출력
print(df['면적'])
print(df.면적)
# 면적이 200보다 큰 거 출력
print(df[df.면적>200].head())

print('------------')
# 단지명, 가격만 출력
print(df.loc[: ,['단지명','가격'] ])
# 단지명, 가격만 10 개만 출력
print(df.loc[:10 ,['단지명','가격'] ])
print(df.loc[:10 ,('단지명','가격') ])

# 가격을 위에서 5개 출력
print(df.가격.head())
print(df['가격'].head())
# 면적이 130 넘는 아파트의 가격만 출력
print(df.가격[df.면적 > 130])
# 면적이 130 넘는 아파트의 가격을 위에서 5개 출력
print(df.가격[df.면적 > 130].head())

print('--------------')
# 면적이 130 넘고 가격이 2억 미만인 아파트의 가격 출력
print(df.가격[(df.면적 >130)  & (df.가격<20000)])
# 면적이 130 넘거나 가격이 2억 미만인 아파트의 가격 출력
print(df.가격[(df.면적 >130)|(df.가격<20000)].head())

# 가격 내림차순으로 출력
df_desc = df.sort_values(by='가격',ascending=False)
print(df_desc.가격)
print('-'*20)

# 9억원 초과하는 가격으로 거래된 단지명(아파트), 가격 출력
print(df.가격[df.가격 > 90000])
# df.loc[원하는 행 조건, 원하는 열 조건]
print(df.loc[df.가격 > 90000 , ['단지명', '가격']])
print('*'*20)
print(df.loc[:,['단지명', '가격']][df.가격>90000])
# 단가 컬럼 생성  ==> 가격 / 면적

# df.단가 는  df['단가'] 와 같지만 없는 컬럼을 생성할 때는 df['단가'] 사용
# df.단가 = df.가격 / df.면적
# print(df.단가)

df['단가'] =  df.가격 / df.면적
print(df.단가)

print(df.loc[:10, ('시군구','면적','단가')])
df1 = df.loc[:10, ('시군구','면적','단가')]
df1.to_csv('apt_df.csv', index = False)
###################
data_dic ={
  'name' : ['aaa','bbb','ccc','ddd'],
  'age' : [22,33,44,55],
  'score' :[97.2,55.6,33.5,22.9]
}

# dic ==> DataFrame 으로 
df2 = pd.DataFrame(data_dic)
print(df2)
print(type(df2))
print(df2.sum())
# 나이 평균
print(df2['age'].mean())
print(df2.age.mean())