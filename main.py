import os;from bisect import*
n=os.listdir('/input')[0]
f=open('/input/'+n);g=open('/output/'+n[:-2]+'out','w');next(f)
for l in f:
 a=[]
 for x in map(int,next(f).split()):j=bisect_left(a,x);a[j:j+1]=x,
 print(len(a),file=g)