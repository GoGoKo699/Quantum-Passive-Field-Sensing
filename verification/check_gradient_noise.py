from math import factorial
from collections import Counter
for d in range(1,6):
    D,T=2**d,41
    def stencil(s,b):
        weights={}
        noise=Counter()
        for t in range(D):
            for j in range(s+t*T,s+t*T+b):
                w=(-1)**(d-t.bit_count())
                weights[j]=w
                noise[j]+=w
                noise[j-1]-=w
        for a in range(d+1):
            v=sum(w*j**a for j,w in weights.items())
            assert v==(0 if a<d else b*factorial(d)*2**(d*(d-1)//2)*T**d)
        assert sum(v*v for v in noise.values())==2*D
        assert sum(v*v for v in weights.values())==b*D
        return {j for j,v in noise.items() if v}
    for b in (1,2,4,8,16):
        first=stencil(0,b)
        assert first.isdisjoint(stencil(b+1,b))
        assert not first.isdisjoint(stencil(b,b))
print('moments, noise variances and guards passed')
