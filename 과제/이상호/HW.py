import requests
from bs4 import BeautifulSoup
import pandas as pd

req = requests.get('https://www.yes24.com/product/category/daybestseller?categoryNumber=001&pageNumber=1&pageSize=24&type=day')

soup = BeautifulSoup(req.content,'html.parser')

rank = soup.select_one('#yesBestList')
rank_list = rank.select('li > div > div.item_info')
result = []
for i in rank_list:
  title = i.select_one('div.info_row.info_name > a.gd_name').text
  author = i.select_one('div.info_row.info_pubGrp > span.authPub.info_auth > a').text
  price = i.select_one('div.info_row.info_price > strong > em').text
  result.append([title,author,price])
print(result)

df = pd.DataFrame(result, columns=('제목','저자','가격'))
df.to_csv('LSH\\yes24.csv',encoding='utf-8-sig',index=False)