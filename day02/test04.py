with open('day02\\singer1.csv', 'r') as inFp:
  with open('day02\\singer1_out.csv','w', encoding='utf-8') as outFp:  
    header = inFp.readline()  # title
    header = header.strip()
    header_list = header.split(',')
    height_idx = header_list.index('평균 키')
    name_idx = header_list.index('이름')
    # print(header_list)  # title만 출력

  # 키가 165 이상인 사람 출력 한 뒤 파일로 내보내기  -->singer1_out.csv
    output = []
    for data in inFp : # 타이틀인 이미 readline 했으므로 내용만 있음
        dataStr = data.strip()  
        row_list = data.split(',')
        if int(row_list[height_idx]) >= 165:
          #  print(row_list[name_idx], row_list[height_idx])
          output.append([row_list[name_idx], row_list[height_idx]])

    print(output)  
    # 리스트를 문자열로 변환   
    row_str = ','.join(map(str,output)) 
    outFp.write(row_str)