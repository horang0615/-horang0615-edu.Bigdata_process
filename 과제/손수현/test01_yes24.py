import re
import requests
from bs4 import BeautifulSoup

# header = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'}
url = 'https://ticket.yes24.com/New/Genre/GenreMain.aspx'
req = requests.get(url)
soup = BeautifulSoup(req.content, 'html.parser')
# print(soup)

# body > section.m2-sec05 > div > div.ms5-l > ul
tbody = soup.select_one('section.m2-sec05 > div > div.ms5-l > ul')
lis = tbody.select('li')

results = []
for i in lis:
  
  # body > section.m2-sec05 > div > div.ms5-l > ul > li:nth-child(2) > a > dl > dt
  rank_text = i.select_one('a > dl > dt').text.strip()
  rank = re.search(r'\d+', rank_text).group() 
  # body > section.m2-sec05 > div > div.ms5-l > ul > li.on > a > dl > dd.ms5-l-txt > p.ms5-l-txt1
  title = i.select_one('p.ms5-l-txt1').text
  # body > section.m2-sec05 > div > div.ms5-l > ul > li.on > a > dl > dd.ms5-l-txt > p.ms5-l-txt2
  date_place = i.select_one('p.ms5-l-txt2').text
  results.append({
    '순위': rank,
    '콘서트이름': title,
    '시간 및 장소': date_place
    })

import pandas as pd
df = pd.DataFrame(results, columns=('순위', '콘서트이름', '시간 및 장소'))
df.to_csv('손수현\\yes24_concert_weekly_rank.csv', encoding='utf-8-sig', index=False)