import requests
from bs4 import BeautifulSoup
import pandas as pd

req = requests.get('https://www.weather.go.kr/w/observation/land/city-obs.do')
soup = BeautifulSoup(req.content, 'html.parser')
print(soup)


#weather_table > tbody

datas = []
tbody = soup.select_one('#weather_table > tbody')
for tr in tbody.select('tr') :
  th = tr.select('th')
  tds = tr.select('td')
  datas.append([th[0].text, tds[4].text, tds[-4].text])

print(datas)  
# 파일로 내보내기
#  # 지역 , 현재기온, 습도 가져와 weather_1002.csv 파일로 내보내기
df = pd.DataFrame(datas, columns=('지역','현재기온','습도'))

df.to_csv('day05\\weather_1002.csv', encoding='utf-8-sig', index=False)