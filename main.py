import os
i=os.getenv('MAKEFUN_INPUT_DIR','/input')
o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
a=open(i+'/'+(f:=os.listdir(i)[0])).read().split()[1:];s=''
while a:
 r=int(a[0]);w=len(a[2])+1
 g=[*('#'*w+'#'.join(a[2:2+r])+'#'*w)];a=a[2+r:]
 e=g.index('E');x={g.index('S')};d=0
 while x and e not in x:
  x={y+t for y in x for t in(1,-1,w,-w)if g[y+t]!='#'}
  for n in x:g[n]='#'
  d+=1
 s+=f"{d*(e in x)or-1}\n"
open(o+'/'+f[:-2]+'out','w').write(s)