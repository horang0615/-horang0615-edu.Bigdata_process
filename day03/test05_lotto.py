import requests
from bs4 import BeautifulSoup

# https://m.dhlottery.co.kr/gameResult.do?method=byWin
req = requests.get('https://m.dhlottery.co.kr/gameResult.do?method=byWin')
soup = BeautifulSoup(req.text, 'html.parser')
# print(soup)
ballNum = soup.find_all('span', class_ ='ball')
#container > div > div.bx_lotto_winnum > span:nth-child(1)
ballNum = soup.select('#container > div > div.bx_lotto_winnum > span.ball')
for i in ballNum:
  print(i.get_text(), end='\t')