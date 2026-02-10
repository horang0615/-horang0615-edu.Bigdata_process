import requests
from bs4 import BeautifulSoup
import pandas as pd

# url = 'https://www.hollys.co.kr/store/korea/korStore.do?pageNo=3&sido=&gugun=&store='
# req = requests.get(url)
# soup = BeautifulSoup(req.content, 'html.parser')

# 1~5페이지의 정보를 result 담아서 리턴
def hollys_store(result):
  for page in range(1,6):
    url = 'https://www.hollys.co.kr/store/korea/korStore.do?pageNo=%d&sido=&gugun=&store=' %page
    req = requests.get(url)
    soup = BeautifulSoup(req.content, 'html.parser')
    # print(soup)

    # 지역, 매장명, 주소, 전화번호
    tbody = soup.select_one('tbody')
    trs = tbody.select('tr')
    for store in trs:
      store_td = store.select('td')
      store_sido = store_td[0].string
      store_name = store_td[1].string
      store_addr = store_td[3].string
      store_phone = store_td[-1].string
      result.append([store_sido,store_name,store_addr,store_phone])
  return

# 지역, 매장명, 주소, 전화번호
result = []
print('-- Hollys store crawling >>>>>>>>>>>>>>')
hollys_store(result)

hollys_df = pd.DataFrame(result, columns=('지역', '매장','주소','전화'))
print(hollys_df)