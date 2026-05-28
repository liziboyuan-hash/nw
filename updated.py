import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F
import numpy as np
import lib
import os
os.environ["KMP_DUPLICATE_LIB_OK"]="TRUE"
Device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
class fitnw(nn.Module):
    def __init__(self):
        super(fitnw,self).__init__()
        self.fc1 =nn.Linear(2,8)
        self.fc2 =nn.Linear(8,1)
    def forward(self,x):
        x=F.relu(self.fc1(x))
        x=self.fc2(x)
        return x
def gm(x):
       x=np.array(x)
       x1=np.cumsum(x)
       z=(x1[:-1]+x1[1:])/2.0
       B=np.array([-z,np.ones(len(z))]).T
       y=x[1:].reshape(-1,1)
       u=np.linalg.lstsq(B,y,rcond=None)[0]
       a,b=u.flatten()
       def f(k):
            return (x[0]-b/a)*np.exp(-a*k)+b/a
       pred=[x[0]]
       for i in range(1,5):
            pred.append(f(i)-f(i-1))
       return pred,a
model= fitnw().to(Device)
criterion = nn.MSELoss()
optimizer = optim.Adam(model.parameters(), lr=0.01)
def train_run(major,yearp):
     percen=major['percent']
     trend,a=gm(percen)
     tranx=torch.FloatTensor([[percen[0],trend[1]],[percen[1],trend[2]],[percen[2],trend[3]]])
     trany=torch.FloatTensor([[percen[1]],[percen[2]],[percen[3]]])
     for i in range (500):
          pre=model(tranx)
          loss=criterion(pre,trany)
          optimizer.zero_grad()
          loss.backward()
          optimizer.step()
     model.eval()
     run_input=torch.FloatTensor([[percen[3],trend[4]]])
     with torch.no_grad():
          re=model(run_input).item()
     for i in range(4):
          percen[i]*=yearp[i]
     percen.append(re*yearp[-1])
     return percen,a
def save(name,rank,ap,path):
     with open(path,'a',encoding='utf-8') as f:
          f.write(f" {name}")
          for i in rank:
               f.write(f" {round(i)}")
          f.write(f" {round(ap,2)}%\n")
if __name__=="__main__":
     years,num,school=lib.data_input('./data/福建高考位次(理).txt')
     with open('./data/福建高考预测(理).txt','w',encoding='utf-8')as f:
               f.write(f"{num}\n")
     for rou,i in enumerate(school,1):
          with open('./data/福建高考预测(理).txt','a',encoding='utf-8')as f:
               f.write(f"{i['name']}   {i['num']}\n")
          print(f"\r当前预测轮数{rou}/{num}")
          for j in range(i['num']):
               rank,ap=train_run(i['major'][j],years)
               ap=(1-abs(ap))*100
               save(i['major'][j]['name'],rank,ap,'./data/福建高考预测(理).txt')
     years,num,school=lib.data_input('./data/福建高考位次(文).txt')
     with open('./data/福建高考预测(文).txt','w',encoding='utf-8')as f:
               f.write(f"{num}\n")
     for rou,i in enumerate(school,1):
          with open('./data/福建高考预测(文).txt','a',encoding='utf-8')as f:
               f.write(f"{i['name']}   {i['num']}\n")
          print(f"\r当前预测轮数{rou}/{num}")
          for j in range(i['num']):
               rank,ap=train_run(i['major'][j],years)
               ap=(1-abs(ap))*100
               save(i['major'][j]['name'],rank,ap,'./data/福建高考预测(文).txt')