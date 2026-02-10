from bs4 import BeautifulSoup
import requests
import pandas as pd

req = requests.get('https://www.weather.go.kr/w/observation/land/city-obs.do')
soup = BeautifulSoup(req.content, 'html.parser')
print(soup)

# 지역, 기온, 습도 출력
#weather_table > tbody
datas = []
tbody = soup.select_one('#weather_table > tbody')
for tr in tbody.select('tr') :  
  th = tr.select('th')
  tds = tr.select('td')
  datas.append([th[0].text,tds[4].text,tds[-4].text])

print(datas)  

# 파일로 내보내기(weather.csv)
df = pd.DataFrame(datas, columns=('지역','현재기온','습도'))
df.to_csv('day04\\weather.csv', encoding='utf-8-sig', index=False)