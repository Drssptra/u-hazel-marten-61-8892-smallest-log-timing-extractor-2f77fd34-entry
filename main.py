import glob,re
f,=glob.glob('/input/*')
print(sum(map(int,re.findall('took=(\d+)ms',open(f).read()))),file=open('/out'+f[3:-2]+'out','w'))