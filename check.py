"""Exact checks for convolution and the spectral numerator. Standard library."""
from fractions import Fraction as F
from collections import defaultdict
from math import comb
def conv(a,b):
    out=defaultdict(F)
    for i,x in a.items():
        for j,y in b.items():
            out[i+j]+=x*y
    return dict(out)
n=0
for rho in [{-1:F(1,2),1:F(1,2)},{-1:F(2,3),2:F(1,3)},{-3:F(1,8),0:F(1,2),1:F(3,8)}]:
    assert sum(rho.values())==1 and sum(x*p for x,p in rho.items())==0
    p={0:F(1)}
    for k in range(1,15):
        prev=p
        p=conv(p,rho)
        tilted=conv(prev,{x:x*v for x,v in rho.items()})
        assert all(tilted[x]==x*v/k for x,v in p.items())
        direct=defaultdict(F)
        by_parts=defaultdict(F)
        for x,u in p.items():
            for y,v in p.items():
                direct[x-y]+=F((x+y)**2,4*k*k)*u*v
                by_parts[x-y]+=tilted[x]*tilted[y]+F((x-y)**2,4*k*k)*u*v
                n+=1
        assert direct==by_parts
        assert direct[0]==sum(x*x*v*v/(k*k) for x,v in p.items())
        if len(rho)==2 and 1 in rho:
            assert direct[0]==F(comb(2*k,k),4**k*(2*k-1))
print(n,'pairs of sums checked exactly')
# If the sole atom of a mixed law is at zero, only the all-atomic
# product can contribute to the equality event for two iid sums.
for mass in (F(1,2),F(3,4),F(99,100)):
    p={0:F(1)}
    for k in range(1,20):
        p=conv(p,{0:mass})
        assert p=={0:mass**k}
        assert sum(x*x*v*v for x,v in p.items())==0
print('Single centered atom checks passed')
