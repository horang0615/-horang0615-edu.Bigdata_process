from bs4 import BeautifulSoup
import requests
import pandas as pd

req = requests.get('https://finance.naver.com/')
soup = BeautifulSoup(req.content, 'html.parser')

total=soup.select('#content > div.article2 > div.section1 > div.group3 > table > tbody')[0]
trs = total.select('tr')
datas = []
for i in trs:
  title = i.select_one('th > a').text 
  num = i.select_one('td').text
  updown = i.select_one('span.blind').text
  datas.append([title, num, updown])
print(datas)

df = pd.DataFrame(datas, columns=('종목', '금액', '보합여부'))
df.to_csv('day04\\interest rate.csv', encoding='utf-8-sig', index=False)