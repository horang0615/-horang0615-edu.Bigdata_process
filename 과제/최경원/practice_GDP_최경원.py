import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://namu.wiki/w/%EA%B5%AD%EA%B0%80%EB%B3%84%20%EB%AA%85%EB%AA%A9%20GDP%20%EC%88%9C%EC%9C%84"
req = requests.get(url)
soup = BeautifulSoup(req.content,"html.parser")
result = []
tbody = soup.select_one("table > tbody")

for tr in tbody.select("tr"):
  tds = tr.select("td")

  rank = tds[0].text.strip()
  country = tds[1].text.strip()
  gdp = tds[2].text.strip()

  if country in ["세계", "국가/지역"] or rank.isdigit() == False:
    continue

  result.append([rank,country,gdp])

df = pd.DataFrame(result, columns=("순위","국가/지역","GDP"))
df.to_csv("day04/GDP1.csv", encoding="utf-8-sig", index=False)
print("CSV 저장 완료")