import glob,bisect as B
for f in glob.glob('/input/*'):
 o='';c=1;a=[]
 for x in map(int,open(f).read().split()):
  if c:p=B.bisect(a,x-1);a[p:p+1]=x,;c-=1;o+=f'{len(a)}\n'*(c<1)
  else:a=[];c=x
 open(f'/output/{f[7:-3]}.out','w').write(o[2:])