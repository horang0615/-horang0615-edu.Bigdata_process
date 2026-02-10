import requests
from bs4 import BeautifulSoup


header = {'User-agent' : 'Mozilla/5.0'}
req = requests.get('https://www.melon.com/chart/index.htm', headers=header)


soup = BeautifulSoup(req.content, 'html.parser')
# print(soup)
#frm > div > table > tbody
tbody = soup.select_one('#frm > div > table > tbody')
trs = tbody.select('tr#lst50')

# 순위, 곡정보, 앨범 출력
datas = []
for tr in trs:
  #lst50 > td:nth-child(2) > div > span.rank
  rank = tr.select_one('span.rank').string
  #lst50 > td:nth-child(6) > div > div > div.ellipsis.rank01 > span > a
  title = tr.select_one('div.ellipsis.rank01 > span > a').string
  #lst50 > td:nth-child(6) > div > div > div.ellipsis.rank02 > a:nth-child(1)
  singer = tr.select_one('div.ellipsis.rank02 > a').text
  #lst50 > td:nth-child(7) > div > div > div > a
  album = tr.select_one('div.rank03 > a').get_text()
  datas.append([rank,title,singer,album])
  # print(album)

print(datas)
# 파일로 내보내기(melon.csv)
import pandas as pd
df = pd.DataFrame(datas, columns=('순위', '제목', '가수','앨범'))
df.to_csv('day04\\melon.csv', encoding='utf-8-sig', index=False)