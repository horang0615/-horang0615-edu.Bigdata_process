import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.yes24.com/product/category/bestseller?categoryNumber=001"
headers = {"User-Agent": "Mozilla/5.0"}

req = requests.get(url, headers=headers)
soup = BeautifulSoup(req.text, "html.parser")

# 책 정보 블록
items = soup.select("#yesBestList > li > div > div.item_info") 

book_list = []
for item in items:
  title = item.select_one('div.info_row.info_name > a.gd_name').get_text(strip=True) 
  author = item.select_one('div.info_row.info_pubGrp > span.authPub.info_auth > a:nth-child(1)').get_text(strip=True) 
  price = item.select_one('div.info_row.info_price > strong ').get_text(strip=True)
  book_list.append([title, author, price])

print(book_list)


df = pd.DataFrame(book_list, columns=["제목", "저자", "가격"])
print(df.head())

df.to_csv("DAY04\\yes24_best.csv", index=False, encoding="utf-8-sig")
print("CSV 저장 완료: yes24_best.csv")
