import requests
from bs4 import BeautifulSoup
import pandas as pd

url = 'https://kin.naver.com/index.nhn'
req = requests.get(url)
soup = BeautifulSoup(req.text, 'html.parser')

box = soup.select("ul.ranking_list > li")

result = []
for li in box:
    title = li.select_one("a.ranking_title").text.strip()
    view = li.select_one("span.recommend_num").text.strip()
    reply = li.select_one("span.reply_num").text.strip()
    result.append([title, view, reply])
print(result)

df=pd.DataFrame(result, columns=('제목', '조회수', '답변수'))
df.to_csv('kin.csv', encoding='utf-8-sig', index=False)



