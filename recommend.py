#冲>200   稳<100>  保 <350
import lib
#school.append({'school_name':sch,'major_num':nump,'major_name':line[0],'predict_rank':line[1],'confirm':line[2]})
path=[["./data/理冲1.txt","./data/理冲2.txt","./data/理稳1.txt","./data/理稳2.txt","./data/理保1.txt","./data/理保2.txt"],["./data/文冲1.txt","./data/文冲2.txt","./data/文稳1.txt","./data/文稳2.txt","./data/文保1.txt","./data/文保2.txt"]]
def qsort(school):
    if len(school)<=1:
        return school
    flag=school[len(school)//2]['predict_rank']
    left=[x for x in school if x['predict_rank'] < flag]
    mid=[x for x in school if x['predict_rank'] == flag]
    right=[x for x in school if x['predict_rank'] > flag]
    return qsort(left)+mid+qsort(right)
def recommend(rank,major):
    open(path[major][0],"w",encoding='utf-8')
    open(path[major][1],"w",encoding='utf-8')
    open(path[major][2],"w",encoding='utf-8')
    open(path[major][3],"w",encoding='utf-8')
    open(path[major][4],"w",encoding='utf-8')
    open(path[major][5],"w",encoding='utf-8')
    c=int(0)
    w=int(0)
    b=int(0)
    school=lib.recommend_data_input("./data/福建高考预测(理).txt") if major==0 else lib.recommend_data_input("./data/福建高考预测(文).txt")
    school=qsort(school)
    for i in range(len(school)):
        if(rank-school[i]['predict_rank']<200 and c<5):
            with open(path[major][0],"a",encoding='utf-8')as f:
                f.write(f"{school[i]['school_name']} {school[i]['major_name']}\n")
            with open(path[major][1],"a",encoding='utf-8')as f:
                f.write("          ")
                for k in school[i]["real_rank"]:
                    f.write(f"{k:<21s}")
                f.write(f"{school[i]['predict_rank']:<21d}\n")
                c+=1
        if(abs(rank-school[i]['predict_rank'])<100 and w<5):
            with open(path[major][2],"a",encoding='utf-8')as f:
                f.write(f"{school[i]['school_name']} {school[i]['major_name']}\n")
            with open(path[major][3],"a",encoding='utf-8')as f:
                f.write("          ")
                for k in school[i]["real_rank"]:
                    f.write(f"{k:<21s}")
                f.write(f"{school[i]['predict_rank']:<21d}\n")
                w+=1
        if(school[i]['predict_rank']-rank>350 and b<5):
            with open(path[major][4],"a",encoding='utf-8')as f:
                f.write(f"{school[i]['school_name']} {school[i]['major_name']}\n")
            with open(path[major][5],"a",encoding='utf-8')as f:
                f.write("          ")
                for k in school[i]["real_rank"]:
                    f.write(f"{k:<21s}")
                f.write(f"{school[i]['predict_rank']:<21d}\n")
                b+=1
        if(b==5):break



if __name__=="__main__":
    recommend(100)