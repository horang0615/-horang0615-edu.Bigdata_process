import requests
from bs4 import BeautifulSoup

uri ="https://astro.kasi.re.kr/learning/pageView/5116"
res = requests.get(uri)
soup = BeautifulSoup(res.content, 'html.parser')
# print(soup)

# 한국천문연구원 
# 행성의 질량, 부피, 평균밀도 구하기

#cont_skip > div.content_wrap > div:nth-child(3)
div = soup.select('#cont_skip > div.content_wrap > div:nth-child(3)')
# print(div)
data =[]
for planet in div :
  name = [th.get_text() for th in planet.select('th[scope="col"]')]
  km = [td.get_text() for td in planet.select('table > tbody > tr:nth-child(4) >td')[1:6]]
  kg = [td.get_text() for td in planet.select('table > tbody > tr:nth-child(3) > td')[1:6]]
  g = [td.get_text() for td in planet.select('table > tbody > tr:nth-child(5) > td')[1:6]]
  


  # 질량(kg ... k1 =태양 질량, k2= 수성 질량, k3 = 금성 질량, k4= 지구 질량, k5= 화성질량)
  # kg1 = planet.select_one('table > tbody > tr:nth-child(3) > td:nth-child(2)').text
  # kg2 = planet.select_one('table > tbody > tr:nth-child(3) > td:nth-child(3)').text
  # kg3 = planet.select_one('table > tbody > tr:nth-child(3) > td:nth-child(4)').text
  # kg4 = planet.select_one('table > tbody > tr:nth-child(3) > td:nth-child(5)').text
  # kg5 = planet.select_one('table > tbody > tr:nth-child(3) > td:nth-child(6)').text

  #부피(km)
  # km_1 = planet.select_one('table > tbody > tr:nth-child(4) > td:nth-child(2)').text
  # km_2 = planet.select_one('table > tbody > tr:nth-child(4) > td:nth-child(3)').text
  # km_3 = planet.select_one('table > tbody > tr:nth-child(4) > td:nth-child(4)').text
  # km_4 = planet.select_one('table > tbody > tr:nth-child(4) > td:nth-child(5)').text
  # km_5 = planet.select_one('table > tbody > tr:nth-child(4) > td:nth-child(6)').text

  #평균밀도 (g)
  # g1 = planet.select_one('table > tbody > tr:nth-child(5) > td:nth-child(2)').text
  # g2 = planet.select_one('table > tbody > tr:nth-child(5) > td:nth-child(3)').text
  # g3 = planet.select_one('table > tbody > tr:nth-child(5) > td:nth-child(4)').text
  # g4 = planet.select_one('table > tbody > tr:nth-child(5) > td:nth-child(5)').text
  # g5 = planet.select_one('table > tbody > tr:nth-child(5) > td:nth-child(6)').text

  data.append([name, kg, km, g])
print(data)


# 파일 내보내기 (planets.csv)
import pandas as pd
df = pd.DataFrame(data, columns=('행성','질량','부피','평균밀도'))
df.to_csv('day04\\planets.csv', encoding='utf-8-sig', index=False)