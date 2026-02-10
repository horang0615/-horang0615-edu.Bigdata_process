import urllib.request 
import datetime
import json

client_id = '0LHQM4VX_MQM6JfkXofa'
client_secret = 'OcPgqpswCg'
def getRequestUrl(url):
  req = urllib.request.Request(url)
  req.add_header("X-Naver-Client-Id", client_id)
  req.add_header("X-Naver-Client-Secret", client_secret)

  try:
    response = urllib.request.urlopen(req)
    if response.getcode() == 200 :
      print("[%s] Url Request Success" % datetime.datetime.now())
      return response.read().decode('utf-8')

  except  Exception as e:
    print(e)
    print("[%s] Error for Url : %s" % (datetime.datetime.now(), url))
    return None
  

                 

def getNaverSearch(node, srcText, start, display):
  base = 'https://openapi.naver.com/v1/search'
  node = "/%s.json" % node    # news.json
  parameters = "?query=%s&start=%s&display=%s" % (urllib.parse.quote(srcText),start,display)

  url = base + node + parameters

  responseDecode = getRequestUrl(url)
  if (responseDecode == None) :
    return None
  else:
    # json 문자열을 파이썬 객체로 변환하기 위해 사용 : loads()
    return json.loads(responseDecode) 

def getPostData(post,jsonResult,cnt):
  title = post['title']
  description = post['description']
  org_link = post['originallink']
  link = post['link']

  # strptime :   날짜와 시간 형식의 문자열을 datetime으로 변환
  pDate = datetime.datetime.strptime(post['pubDate'],
                                     '%a, %d %b %Y %H:%M:%S +0900')
  # strftime :  날짜와 시간(datetime)을 문자열로 출력
  pDate = pDate.strftime('%Y-%m-%d %H:%M:%S')
  jsonResult.append({'cnt' : cnt, 'title':title, 'description':description,
                     'org_link' : org_link, 'link' :org_link })
  # print(jsonResult)


def main():
  node = 'news'
  srcText = input('검색어를 입력하세요')
  cnt = 0
  jsonResult = []

  jsonResponse = getNaverSearch(node, srcText, 1,100)
  total = jsonResponse['total']

  while((jsonResponse!= None) and (jsonResponse['display'] !=0)):
    for post in jsonResponse['items']:
      cnt +=1
      getPostData(post,jsonResult,cnt)

    start = jsonResponse['start'] + jsonResponse['display']
    if start == 1001: break    # 네이버 뉴스는 1000개까지만 무료 제공됨
    jsonResponse = getNaverSearch(node, srcText, start, 100) 

  print('전체 검색 : %d 건' % total) 
  # dumps() :파이썬 객체를 Json문자열로 변환
  with open('%s_naver_%s.json' % (srcText, node),'w', encoding='utf8') as  outfile:
    jsonFile = json.dumps(jsonResult, indent=4, sort_keys=True, ensure_ascii=False)
    outfile.write(jsonFile)





  print("가져온 데이터 : %d 건" %(cnt))

main()