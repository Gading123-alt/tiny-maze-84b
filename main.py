import os;E=os.environ.get;I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output');f,=os.listdir(I);L=open(I+'/'+f).read().split();i=1;o=''
while i<len(L):
 R,C=map(int,L[i:i+2]);i+=2;s='#'.join(L[i:i+R]);i+=R
 d={s.find('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-C-1,x+C+1:
   if y not in d and-1<y<len(s)and s[y]!='#':d[y]=d[x]+1;q+=y,
 o+=str(d.get(s.find('E'),-1))+'\n'
open(O+'/'+f[:-3]+'.out','w').write(o)