import requests
from bs4 import BeautifulSoup

url = 'https://www.hollys.co.kr/store/korea/korStore.do'
req = requests.get(url)
soup = BeautifulSoup(req.content, 'html.parser')
# print(soup)

# 지역, 매장명, 주소, 전화번호
tbody = soup.select_one('tbody')
trs = tbody.select('tr')
coffee_stores = []
for store in trs:
  store_td = store.select('td')
  store_sido = store_td[0].string
  store_name = store_td[1].string
  store_addr = store_td[3].string
  store_phone = store_td[-1].string
  coffee_stores.append([store_sido,store_name,store_addr,store_phone])

print(coffee_stores)
# 파일로 내보내기 (hollys.csv)
import pandas as pd
df = pd.DataFrame(coffee_stores, columns=('지역','매장명','주소', '전화번호'))
df.to_csv('day04\\hollys.csv', encoding='utf-8-sig', index=False)