import glob
p=glob.glob('/input/*')[0];o=open(f'/output/{p[7:-2]}out','w');t=open(p).read().split()[1:]
while t:
 r,c=map(int,t[:2]);c+=1;g='#'.join(t[2:r+2])+'#'*c;t=t[r+2:];s,e=map(g.find,"SE");a=b={s};d=0
 while a-{e}==a and a:b,a=a,{x+j for x in a for j in(-c,-1,1,c)if g[x+j]>'#'}-b;d+=1
 print(a and d or-1,file=o)
