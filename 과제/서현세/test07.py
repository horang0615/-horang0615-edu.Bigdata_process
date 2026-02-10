import requests
from bs4 import BeautifulSoup

url = 'https://entertain.daum.net/ranking/keyword'
headers = {'User-Agent': 'Mozilla/5.0'}  

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

movies = soup.select('.list_topkey')

for movie in movies:
    rank = movie.select_one('.tit_thumb').text.strip()       
    title = movie.select_one('.relate_news').text.strip()       


    print(f'순위: {rank}, 제목: {title}')
