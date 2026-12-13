import glob;p=glob.glob('/input/*')[0];_,*a=open(p).read().split();o=open(f'/output{p[6:-2]}out','w')
while a:
 r,w=map(int,a[:2]);w+=1;m='#'.join(a[2:r+2])+'#'*w;a=a[r+2:];f=v={m.find('S')};d=0
 while f and m.find('E')not in f:v,f,d=f,{x+d for x in f for d in{w,-w,1,-1}if m[x+d]>'#'}-v,d+1
 print(d if f else-1,file=o)
