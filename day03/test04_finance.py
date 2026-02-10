import requests
from bs4 import BeautifulSoup




################
# 252670    251340
# [['KODEX 200선물인버스2X', '1,060'], ['KODEX 코스닥150선물인버스', '3,232']]
result = []
code = [252670, 251340]
for i in code:
  url = 'https://finance.naver.com/item/main.naver?code='+str(i)
  req = requests.get(url)
  soup = BeautifulSoup(req.text, 'html.parser')
  

  #middle > div.h_company > div.wrap_company > h2 > a
  kodex =soup.select_one('#middle > div.h_company > div.wrap_company > h2 > a').string

  ###    div > p.no_today
  today = soup.select_one('div > p.no_today')
  # print(today)
  today_value = today.select_one('span.blind').text
  result.append([kodex,today_value])

print(result)  