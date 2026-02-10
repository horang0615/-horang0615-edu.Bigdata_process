import requests
from bs4 import BeautifulSoup

url = "http://finance.naver.com/marketindex/"
res  = requests.get(url)

soup = BeautifulSoup(res.content, 'html.parser')
# print(soup)



#exchangeList > li  ==> 여러개

# 결과
# [['미국 USD', '1,395.20', ' 0.30', '하락'],
#  ['일본 JPY(100엔)', '943.05', ' 2.38', '하락'], 
#  ['유럽연합 EUR', '1,646.41', ' 2.37', '하락'],
#  ['중국 CNY', '195.98', ' 0.20', '하락']]
result = []
for i in soup.select('ul#exchangeList > li') :  # i 는 각각의 li
   #exchangeList > li:nth-child(4) > a.head.cny > h3
  name =  i.select_one('a.head > h3.h_lst').text
  #exchangeList > li.on > a.head.cny > div > span.value
  value = i.select_one('div.head_info > span.value').text
  change = i.select_one('div.head_info > span.change').text
  blind = i.select_one('div.head_info > span.blind').text
  result.append([name,value,change,blind])

print(result)

