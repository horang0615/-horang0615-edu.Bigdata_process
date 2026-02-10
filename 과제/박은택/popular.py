import requests
from bs4 import BeautifulSoup
import pandas as pd

url='https://finance.naver.com/world/'
req=requests.get(url)
soup=BeautifulSoup(req.content,'html.parser')

info=soup.select('#as8 > table > tbody>tr')
res=[]
for i in info:
  title=i.select_one('a').text
  pr=i.select_one('td:nth-child(2)').text
  ud=i.select_one('td:nth-child(3)').text.strip().split()
  ud=' '.join(ud)
  res.append([title,pr,ud])

df=pd.DataFrame(res,columns=('종목', '현재가', '전일비'))
df.to_csv('day04/popular.csv',encoding='utf-8-sig', index=False)
print(res)