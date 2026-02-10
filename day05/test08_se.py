from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import urllib.request as req

url = "https://www.google.com/imghp"
query ='토끼'
driver = webdriver.Chrome()
driver.get(url)
time.sleep(3)
search_box = driver.find_element(By.NAME,'q')
search_box.send_keys(query)
search_box.submit()

time.sleep(5)

# 현재 페이지의 세로 스크롤의 위치
last_height = driver.execute_script("return window.scrollY")

interval = 2
#  현재 페이지의 전체 스크롤
pre_height = driver.execute_script("return document.body.scrollHeight")
print(pre_height)
while True :
  driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")
  time.sleep(interval)

  curr_height = driver.execute_script("return document.body.scrollHeight")
  if curr_height == pre_height :
    break
  pre_height  =  curr_height

# 경로지정하여 폴더 생성
save_path  = f"C:/jung/BIGDATA/data/google/{query}"
import os
if not os.path.exists(save_path):
  os.makedirs(save_path)


img_elements = driver.find_elements(By.CSS_SELECTOR, 'div.H8Rx8c img.YQ4gaf')
# f"" --> f-string  : 문자열안에 변수를 {} 안에 적는 방법
imgs = []
for index, img in enumerate(img_elements):
   try:
     img_src = img.get_attribute('src')
     img_alt = img.get_attribute('alt')
     if img_src and "http" in img_src :
        imgs.append({'src' : img_src , 'alt' :img_alt })
        #다운로드
        req.urlretrieve(img_src,f"{save_path}/{query}_{index}.png")
        print(f"{index} :다운로드 완료 - {img_alt}")
   except:  
     pass
driver.close()   