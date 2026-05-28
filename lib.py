def data_input(path):
    with open(path,'r',encoding='utf-8')as f:
          year=list(map(int,f.readline().split()))
          num=int(f.readline().rstrip())
          school=[]
          for i in range(num):
               maj=[]
               line =f.readline().strip().split()
               sch =line[0]
               nump=int(line[1])
               for j in range(nump):
                    line =f.readline().strip().split()
                    major=line[0]
                    rank=list(map(int,line[1:]))#提供近四年数据
                    perc=[rank[k]/year[k] for k in range(4)]
                    maj.append({"name":major,"percent":perc})
               school.append({'name':sch,'num':nump,'major':maj})
    return year,num,school
def recommend_data_input(path):
    with open(path,'r',encoding='utf-8')as f:
          num=int(f.readline().rstrip())
          school=[]
          for i in range(num):
               line =f.readline().strip().split()
               sch =line[0]
               nump=int(line[1])
               for j in range(nump):
                    line =f.readline().strip().split()
                    school.append({'school_name':sch,'major_num':nump,'major_name':line[0],'real_rank':line[1:-2],'predict_rank':int(line[-2]),'confirm':line[-1]})
    return school