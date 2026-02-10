import requests
from bs4 import BeautifulSoup
import pandas as pd

req = requests.get('https://startcoding.pythonanywhere.com/basic')
soup = BeautifulSoup(req.content, 'html.parser')

items = soup.select('.product')

item1 = []
for item in items: # items 안에 있는 상품을 하나씩 꺼내서 item에 담겠다
  category = item.select_one('.product-category').text # item에서 원하는 정보 하나를 select_one을 이용해 꺼냄. 
  name = item.select_one('.product-name').text 
  link = item.select_one('.product-name > a').attrs['href']
  price = item.select_one('.product-price').text.split('원')[0].replace(',', '')
  item1.append([category, name, link, price])
print(item1)

# csv 파일로 내보내기 
df = pd.DataFrame(item1, columns=('카테고리', '제품 이름', '상품 상세페이지 링크', '가격'))
df.to_csv('item_list.csv', encoding='utf-8-sig', index=False)
