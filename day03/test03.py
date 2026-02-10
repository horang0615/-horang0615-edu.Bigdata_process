import requests
from bs4 import BeautifulSoup


url = 'https://finance.naver.com/item/main.naver?code=252670'
req = requests.get(url)
soup = BeautifulSoup(req.text, 'html.parser')
# print(soup)

#middle > div.h_company > div.wrap_company > h2 > a
print(soup.select_one('#middle > div.h_company > div.wrap_company > h2 > a').string)

###    div > p.no_today
today = soup.select_one('div > p.no_today')
# print(today)
today_value = today.select_one('span.blind')
print(today_value.text)