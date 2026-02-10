import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://series.naver.com/novel/top100List.series"
req = requests.get(url)
soup = BeautifulSoup(req.content, 'html.parser')

ul = soup.select('div > ul.comic_top_lst')
data = []
for i in ul:
  lis = i.select('li')
  for j in range(len(lis)):
    title = lis[j].select_one('h3 > a').text
    score = lis[j].select_one('p > em.score_num').text+'점'
    author = lis[j].select_one('span.author').text
    content = lis[j].select_one('p.dsc').text
    data.append([title, score, author, content])
print(data)

df = pd.DataFrame(data, columns=('제목','평점','저자','내용'))
df.to_csv('day04\\top20webnovel.csv', encoding='utf-8-sig', index=False)