import glob
p=glob.glob('/input/*')[0];f=open('/output/%sout'%p[7:-2],'w')
for m in open(p).read().split(' ')[1:]:
 w=len(m.split()[1])+1;g=m+'#'*w
 e=g.find('E');q={g.find('S')};v={n:=0}
 while{e}-q and q:n+=1;q={x+d for x in q for d in(1,-1,w,-w)if g[x+d]>'#'}-v;v|=q
 print(n*(e in q)or-1,file=f)