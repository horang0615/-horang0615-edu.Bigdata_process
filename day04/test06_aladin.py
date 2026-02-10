import requests
from bs4 import BeautifulSoup
import pandas as pd


url = 'https://www.aladin.co.kr/shop/common/wbest.aspx'
req = requests.get(url)
soup = BeautifulSoup(req.text, 'html.parser')
# print(soup)
# 알라딘의 주간 베스트  출력

book_box = soup.select('div.ss_book_box')
books = []

for book in book_box:
  book_lis = book.select('div.ss_book_list > ul > li')
  # 제목, 저자, 가격 
  title = book.select_one('a.bo3').text
  author = book_lis[2].select_one('a')
  if author != None :
    author = author.text
  else :   author ='미상'
  price = book_lis[3].select_one('span').text +'원'

  books.append([title,author,price])
print(books)
# 파일 내보내기(aladin_weekbest.csv)

df = pd.DataFrame(books , columns=('제목', '저자', '가격'))
df.to_csv('day04\\aladin_weekbest.csv', encoding='utf-8-sig', index=False)