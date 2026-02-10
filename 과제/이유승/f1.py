from bs4 import BeautifulSoup
import requests
import pandas as pd

url = 'https://www.formula1.com/'
req = requests.get(url)
soup = BeautifulSoup(req.content, 'html.parser')

# POS, DRIVER, NATIONALITY, TEAM, PTS
datas = []

# tbody
tBody = soup.select_one('tbody.Table-module_tbody__KEiSx')
# tr
tRows = tBody.select('tr.Table-module_body-row__shKd-')

for i in tRows:
  tdTags = i.select('td')

  pos = tdTags[0].text
  driver = tdTags[1].text.replace('\xa0', ' ')
  driverName = driver[:-3]
  nationality = tdTags[2].text.replace('Flag of ', '')
  team = tdTags[3].text
  pts = tdTags[4].text

  datas.append([pos, driverName, nationality, team, pts])
  
print(datas)

# csv 파일로 내보내기
df = pd.DataFrame(datas, columns=('POS', 'DRIVER', 'NATIONALITY', 'TEAM', 'PTS'))
df.to_csv('day04\\f1.csv', encoding='utf-8-sig', index=False)