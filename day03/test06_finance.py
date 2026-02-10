import requests
from bs4 import BeautifulSoup

url = "http://finance.naver.com/marketindex/"
res  = requests.get(url)

soup = BeautifulSoup(res.content, 'html.parser')
# print(soup)


#exchangeList > li.on > a.head.usd
#exchangeList > li:nth-child(1) > a.head.usd > div

#exchangeList > li.on > a.head.usd > h3

txt = soup.select_one('#exchangeList > li.on > a.head.usd > div')
print(txt)
print('value >>', txt.select('span')[0].string)
print('value1 >>', txt.select('span')[3].string)
print('value2 >>', txt.select('span')[4].string)
print('-----------')
#exchangeList > li:nth-child(1) > a.head.usd > div > span.value
# value = soup.select_one('#exchangeList > li:nth-child(1) > a.head.usd > div > span.value')
value = soup.select_one('#exchangeList > li > a.head.usd > div > span.value')
print(value.text)

#exchangeList > li.on > a.head.usd > div > span.blind

#    //*[@id="exchangeList"]/li[1]/a[1]/div/span[4]