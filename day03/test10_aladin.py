import requests
from bs4 import BeautifulSoup

bookUrl = 'https://www.aladin.co.kr/shop/wbrowse.aspx?CID=351' 
# 결과
# [['이게 되네? 제미나이 노트북LM 미친 활용법 51제', '오힘찬 지음 | 골든래빗(주)', '21,600'], 
#  ['이게 되네? 클로드 MCP 미친 활용법 27제', '박현규 지음 | 골든래빗(주)', '21,600'], 
#  ['이게 되네? 챗GPT 미친 기획 X 마케팅 59제', '이나현.황성민 지음 | 골든래빗(주)', '23,400'], 
#  ['이게 되네? 챗GPT 미친 활용법 71제', '오힘찬 지음 | 골든래빗(주)', '21,600']]

# 책제목, 저자 ,가격 가져오기
htmlObject = requests.get(bookUrl)
bsObject = BeautifulSoup(htmlObject.content, 'html.parser')
# body > div.browse-wrap > div.browse-right > div:nth-child(9) > ul
# /html/body/div[3]/div[3]/div[4]/ul


# item = bsObject.select_one('ul.b-booklist')
item = bsObject.select('ul.b-booklist')[0]
all_text = item.select('div.b-text')
books =[]

for book in all_text :
  # 저자
  author = book.select_one('div.b-author').text
  price = book.select_one('div.b-price > strong').text  # div.b-price > strong
  #  h4 > a
  title = book.select_one('h4 > a').text
  books.append([author,price,title])

print(books)  

 