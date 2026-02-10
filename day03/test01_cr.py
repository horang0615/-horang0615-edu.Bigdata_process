from bs4 import BeautifulSoup

html =  """
  <html><body>
    <h1>스크레이핑이란?</h1>
    <p>웹 페이지를 분석하는 것</p>
    <p>원하는 부분을 추출하는 것</p>
  </body></html>
"""
print(html)
soup = BeautifulSoup(html, 'html.parser')
print(soup)
print("-------")
h1 = soup.html.body.h1
print('h1 >> ',h1)
p = soup.html.body.p
print('p >>',p)
p1 = p.next_sibling.next_sibling
print('p1 >>',p1)
h1 = soup.find('h1')
print('h1 find >>',h1)
p = soup.find('p')
print('p find >>',p)
p_list = soup.findAll('p')
print('p_list findAll >>',p_list)
p_set = soup.find_all('p')
print('p_set find_all >>',p_set)

print('========select ====')
h1 = soup.select_one('h1')
print('h1 select_one  >>',h1)
p = soup.select_one('p')
print('p select_one  >>',p)
p_list = soup.select('p')
print('p_list select  >>',p_list)

print('========문자만 출력 ====')
print(h1.text)
print(h1.string)
print(h1.getText())

print(p.text)
print(p.string)
print(p.getText())

print(p_list[1].text)

