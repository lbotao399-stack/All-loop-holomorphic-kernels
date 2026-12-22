"""Reconstruct the SO(9) and Sp(4) quotient comparison from the deposited tables.
Pass the algorithms directory of quantum-lifts-results at b6867afb6a92f6aea4a0001f841a6cbd59b22980.
"""
import csv, gzip, sys
from collections import Counter
from itertools import permutations
from pathlib import Path
if not __debug__:
    raise SystemExit("Run without -O so all checks execute.")
if len(sys.argv) != 2:
    raise SystemExit("Usage: python3 checks/verify_quotients.py /path/to/quantum-lifts-results/algorithms")
root=Path(sys.argv[1])
def data(path):
    with gzip.open(root/path,"rt") as f:
        yield from csv.DictReader(f)
def classical(group):
    result=Counter()
    for row in data(group):
        j,p,m,x,y,z,Y=[int(row[k]) for k in ("j","n_plus","n_minus","theta_1","theta_2","theta_3","length")]
        if j>33: continue
        t=x+y+z
        assert j==2*t+3*(p+m)
        result[j,t+Y+2*(p+m),2*x-t+Y,2*y-t+Y,2*z-t+Y,t+p+m-Y,p-m]+=int(row['outside_stable'])
    return result
def compact(values):
    # Apply the SU(3) and SU(2) Weyl denominators in doubled weights.
    w=Counter()
    for (j,e,x,y,z,l,r),n in values.items():
        if n: w[j,x+l,y+l,z+l,r,l]+=n
    answer=Counter()
    size=0
    for k in w:
        j,x,y,z,r,l=k
        if min(x-y,y-z,r)<0:continue
        for p in permutations(range(3)):
            sign=(-1)**sum(p[i]>p[h] for i in range(3) for h in range(i+1,3))
            v=tuple(t+2*(p[i]-i) for i,t in enumerate((x,y,z)))
            answer[k]+=sign*(w[(j,*v,r,l)]-w[(j,*v,r+2,l)])
        assert answer[k]>=0
        size+=answer[k]*(x-y+2)*(y-z+2)*(x-z+4)*(r+1)//16
    assert size==sum(w.values())
    return +answer
def charges(row):
    return tuple(int(row[s]) for s in ('j','2E','2R1','2R2','2R3','2JL','2JR'))
a=classical('so9_window_20261221/data/so9.csv.gz')
b=classical('sp4_33_20261221/data/sp4.csv.gz')
classical_differences=set()
after_lift={}
for row in data('so9_sp4_33_20261221/data/physical.csv.gz'):
    k=charges(row)
    assert k not in after_lift
    if row['SO9_classical']!=row['Sp4_classical']: classical_differences.add(k)
    assert int(row['SO9_classical'])-int(row['SO9_d1_out'])-int(row['SO9_d1_in'])==int(row['SO9_after'])
    assert row['SO9_after']==row['Sp4_after']==row['Sp4_classical']
    after_lift[k]=(int(row['SO9_after']),int(row['SO9_outside_stable_after']))
    assert a[k]==int(row['SO9_outside_stable_after'])+int(row['SO9_d1_out'])
    assert b[k]==int(row['Sp4_outside_stable_after'])
s,t,u,v=Counter(),Counter(),Counter(),Counter()
totals=Counter()
for row in data('so9_sp4_marked_20261221/data/physical.csv.gz'):
    k=charges(row)
    assert k not in s
    f,h,i,j,x,y,l,d,q=(int(row[name]) for name in (
        'input','survivors','SO9_leading','Sp4_leading','SO9_double','Sp4_simple',
        'Laurent_rank','relations','quotient'))
    assert (h,h-i)==after_lift[k]
    assert f-l==d
    s[k],t[k],u[k],v[k]=h-i,h-j,h-i-x,h-j-y
    assert u[k]==v[k]==q==h-l and t[k]==b[k]
    totals.update(dict(inputs=f,survivors=h,marked=l,relations=d,double=x,simple=y))
assert len(s)==79579 and len(classical_differences)==4120 and a.keys()==b.keys()==s.keys()==after_lift.keys()
print("weights",len(s),"classical cohomology discrepancies",len(classical_differences),totals)
def compare(left,right):
    return {k for k in left.keys()|right.keys() if left[k]!=right[k]}
stages=[(a,b),(s,t),(s,v),(u,v)]
sets=[]
for left,right in stages:
    diff=compare(left,right)
    sets.append(diff)
    print(sum(left.values()),sum(right.values()),len(diff),len(compare(compact(left),compact(right))))
print('retained',len(sets[1]&sets[0]),'introduced',len(sets[1]-sets[0]),'new after first division',len(sets[2]-sets[1]))
print("nonzero weights",len(+u),"compact labels",len(compact(u)),"copies",sum(compact(u).values()))
def at(level,values):return sum(n for k,n in values.items() if k[0]==level)
for level in range(28,34):
    print(level,*[at(level,values) for values in [a,b,s,t,u,compact(u)]],*[sum(k[0]==level for k in diff) for diff in sets])
assert [(sum(x.values()),sum(y.values()),len(d),len(compare(compact(x),compact(y)))) for (x,y),d in zip(stages,sets)]==[(77269,7717,2941,340),(1009,7717,1047,59),(1009,986,17,3),(986,986,0,0)]
assert (len(sets[1]&sets[0]),len(sets[1]-sets[0]),len(sets[2]-sets[1]))==(909,138,0)
assert (len(+u),len(compact(u)),sum(compact(u).values()))==(318,23,29)
assert [at(j,u) for j in range(30,34)]==[10,60,228,688]
assert Counter(k[0] for k in sets[2])==Counter({32:3,33:14})
assert [at(j,compact(u)) for j in range(30,34)]==[1,2,9,17]
assert totals==dict(inputs=127344996,survivors=118848816,marked=118847830,relations=8497166,simple=6731,double=23)
def sums(rows,columns):
    result=Counter()
    for row in rows:
        result.update({k:int(row[k]) for k in columns.split()})
    return result
m=Counter()
for row in data('so7_sp3_29_20261221/data/marked.csv.gz'):
    x,y=int(row['SO7_leading']),int(row['Sp3_leading'])
    h=int(row['survivors'])
    assert x+int(row['SO7_simple'])==y+int(row['Sp3_simple'])==int(row['Laurent_image'])==h-int(row['outside'])
    m.update({k:int(v) for k,v in list(row.items())[7:]})
print('rank three',m)
assert (m['inputs'],m['Laurent_kernel'],m['Laurent_image'],m['outside'])==(15428507,3015888,12412619,321)
with open(root/'so7_sp3_29_20261221/data/levels.csv') as f:
    c=sums(csv.DictReader(f),'charges classical_differences SO7_classical Sp3_classical SO7_d1_out SO7_after')
    print(c)
    assert list(c.values())==[44348,1312,12423506,12412940,5283,12412940]
p=sums(data('sp2_window_20261221/level32/data/proper.csv.gz'),'survivors marked mixed_mod_marked outside_all_products')
assert list(p.values())==[25476343,25472083,120,4140]
with open(root/'sp2_window_20261221/level32/data/levels.csv') as f:
    c=sums(csv.DictReader(f),'classical d1_out survivors simple Laurent_image Laurent_kernel outside')
    print('rank two',c,p)
    assert list(c.values())==[25476393,25,25476343,35673,25472083,49962625,4260]
su=Counter()
for row in data('su4_window_20261221/data/su4-29.csv.gz'):
    su.update({'blocks':1,'classical':int(row['classical']),'stable':int(row['stable']),int(row['j']):int(row['outside_stable'])})
print('SU(4)',+su)
assert +su==Counter({'blocks':144530,'classical':30681131,'stable':30681089,28:6,29:36})
print("All dimension and mismatch checks passed.")
