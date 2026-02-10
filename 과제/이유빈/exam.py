import requests
from bs4 import BeautifulSoup
import pandas as pd

# 원하는 사이트
url = 'https://movie.naver.com/'
req = requests.get(url)
soup = BeautifulSoup(req.content,'html.parser')
print(soup)

items = []
# 제목, 장르, 평점, 개봉일
#main_pack > div.sc_new.cs_common_module.case_list.color_5._au_movie_list_content_wrap > div.cm_content_wrap > div > div > div > div.card_content._result_area > div.card_area._panel
movies = soup.select('#main_pack div.card_area._panel .card_item')
for movie in movies :
  info = movie.select_one('div.info')
  title = movie.select_one('div.area_text_box a').text
  genre = info.select('dd')[0].text
  rating = info.select('dl.info_group')[1].select('dd')[1].select_one('span').text
  date = info.select('dl.info_group')[1].select('dd')[0].text
  #print(date)
  items.append([title, genre, rating, date])
print(items)

df = pd.DataFrame(items, columns=('제목','장르','평점','개봉일'))
df.to_csv('day04\\naver_movie.csv', encoding='utf-8-sig', index=True)