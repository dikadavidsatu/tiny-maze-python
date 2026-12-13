import os
n=os.listdir('/input')[0]
t=open('/input/'+n).read().split()
i=1;o=[]
for _ in[0]*int(t[0]):
 r,c=map(int,t[i:i+2]);i+=2;g='#'.join(t[i:i+r]);i+=r;s=g.find('S');e=g.find('E');q=[s];v=[-1]*len(g);v[s]=0
 for x in q:
  if x==e:break
  for y in(x-1,x+1,x-c-1,x+c+1):
   if 0<=y<len(g)and g[y]!='#'and v[y]<0:v[y]=v[x]+1;q.append(y)
 o.append(str(v[e]))
open('/output/'+n[:-2]+'out','w').write('\n'.join(o))
