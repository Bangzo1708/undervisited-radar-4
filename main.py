import json,math as m,os,sys
os.umask(18)
def M(a):
 a=sorted(a);n=len(a);return(a[n//2]+a[~n//2])/2
def S(L):return M([(L[j]-L[i])/(j-i)for i in range(len(L))for j in range(i+1,len(L))])
A=sys.argv[1:]
if A[1:]:P,O=A[:2]
else:
 i=(A[0].split('/')[-1]if A else sorted(os.listdir('/input'))[0]).removesuffix('.in');P='/input/'+i+'.in';O='/output/'+i+'.out'
G=json.load(open(P))['games']
h=[];c=[]
for g in G:
 d=g['daily_visits'];k=0
 while k<len(d)and not d[k]:k+=1
 d=d[k:];z=[x for x in d if x];L=[m.log(x+1)for x in d]
 if len(z)==14:h.append(S(L))
 if g['visits']>=25000or len(z)<5:continue
 s=S(L)
 if L[-1]-L[-4]<-.6:continue
 b=sorted(z[-5:])[1];q=min(s,.18)*(.835+.165*(min(g['favorites']/g['visits']/.1,1)+min(g['avg_session_min']/20,1)))
 p=b*(m.exp(30*q)-1)/q if q else 30*b
 if g['visits']+p>=95000:c.append((g['visits']+p,g['id']))
H=M(h)if h else 0
n=0 if H<-.01 else 2 if H<-.002 else 4 if H<.02 else 10
c.sort(reverse=True);os.makedirs(O.rsplit('/',1)[0],exist_ok=True)
json.dump({'ranked':[x[1]for x in c[:n]]},open(O,'w'))
