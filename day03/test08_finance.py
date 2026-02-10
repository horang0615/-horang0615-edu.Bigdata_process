import requests
from bs4 import BeautifulSoup

url = "https://finance.naver.com/"
res  = requests.get(url)

soup = BeautifulSoup(res.content, 'html.parser')
# print(soup)
# 결과
# [['삼성전자', '85,300', '600'],
#  ['SK하이닉스', '357,000', '4,000'], 
#  ['두산에너빌리..', '65,600', '2,500'], 
#  ['셀트리온', '176,400', '7,800']
#  ['알테오젠', '466,000', '16,000']]

#container > div.aside > div > div.aside_area.aside_popular > table > tbody
tody = soup.select_one('#container > div.aside > div > div.aside_area.aside_popular > table > tbody')
trs = tody.select('tr')
datas = []
for i in trs:
  # print(i)
  title = i.select_one('th > a').text   # th > a
  curr_price = i.select_one('td').text
  updown = i.select_one('td > span').string.strip()
  #container > div.aside > div > div.aside_area.aside_popular > table > tbody > tr:nth-child(1) > td:nth-child(3) > em > span
  updown_value = i.select_one('td > em > span.blind').string
  datas.append([title,curr_price,updown,updown_value])
print(datas)  



