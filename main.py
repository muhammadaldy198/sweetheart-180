import glob,json
a,d,h,s=json.load(open(f:=glob.glob('/input/*')[0])).values()
json.dump(dict(reply=' '.join([a,'safe+rant alone+game hype yay+hug nap'.split()['noxai'.index(d[1])]]+[x for x in h if x>'n'and any(v in s.lower()for v in x.lower().split()if v[2:])]),remember=[s]),open(f'/output/{f[7:-3]}.out','w'))