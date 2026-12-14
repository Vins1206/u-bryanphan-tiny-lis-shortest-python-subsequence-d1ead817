import bisect,glob
f,=glob.glob('/input/*')
a=map(int,open(f).read().split());n=next
w=open(f'/output/{f[7:-2]}out','w').write
for _ in[0]*n(a):
 t=[]
 for x in map(n,[a]*n(a)):
  i=bisect.bisect_left(t,x);t[i:i+1]=x,
 w(f'{len(t)}\n')