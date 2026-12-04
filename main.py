import json,os,re
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay sorry rest breathe vent thrilling company game'.split()))
w=re.compile(r'[^\W_]+').findall
n=lambda s:[x for x in w(s)if x[0].isupper()]
f=os.listdir('/input')[0]
c=json.load(open('/input/'+f,'rb'))
h,g,m,d=map(c.get,sorted(c))
q={x.lower()for x in w(g)if len(x)>=3}
b=[t[6:]for t in h if t[0]=='u'and{x.lower()for x in w(t[6:])if len(x)>=3}&q]
e=[*dict.fromkeys(x for t in b for x in n(t)if x not in w(d))]
j=' '.join(e)
r=f"oh {d} {M[m]} {j} tell me more."
if len(r)>400:r=f"{d} {M[m]} {j}."
if[x.lower()for x in w(r)]==next(([x.lower()for x in w(t[11:])]for t in h[::-1]if t[0]=='c'),None):r=r[:-1]+' '+M[m]+'.'
v=[*dict.fromkeys(n(g))]
s=[];u=''
for x in v:
 if len(u+x)>99:s.append(u[1:]);u=' '+x
 else:u+=' '+x
if v:s.append(u[1:])
open('/output/'+f[:-3]+'.out','wb').write((json.dumps({'reply':r,'remember':s[:10]})+'\n').encode())
