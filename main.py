import os
from bisect import*
f=os.listdir('/input')[0]
d=map(int,open('/input/'+f).read().split())
w=open('/output/'+f[:-2]+'out','w')
for _ in range(next(d)):
 s=[]
 for x in [next(d)for _ in range(next(d))]:
  j=bisect_left(s,x);s[j:j+1]=[x]
 print(len(s),file=w)
