import requests
from bs4 import BeautifulSoup

url = "https://finance.naver.com/sise/"    # 국내 증시 10개 출력
res  = requests.get(url)

soup = BeautifulSoup(res.content, 'html.parser')
result = []
#popularItemList
#popularItemList > li  ===> li가 여러개

for i  in  soup.select('#popularItemList > li')  :  # li는 각각의 li
   #popularItemList > li:nth-child(1) > a
  name =   i.select_one('a').text
  #popularItemList > li:nth-child(1) > span
  change =  i.select_one('span').text
  updown_value = i.select_one('span.blind').text
  result.append([name,change,updown_value])
print(result)






