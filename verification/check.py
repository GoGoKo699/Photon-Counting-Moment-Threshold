"""Direct Wick contractions of full moments, with no centered-graph counts."""
from functools import lru_cache
from math import prod, isclose, sqrt


@lru_cache(None)
def gaussian(pattern, signs, b):
    d = len(pattern)
    n = len(set(pattern))

    @lru_cache(None)
    def pair(seq):
        if not seq:
            return 1.
        i = seq[0]
        val = 0.
        for k, j in enumerate(seq[1:], 1):
            x,y = pattern[abs(i)-1],pattern[abs(j)-1]
            c = sqrt(b)*signs[x*n+y] if i*j>0 else float(x==y)
            if c:
                val += c*pair(seq[1:k]+seq[k+1:])
        return val
    return pair(tuple(range(1,d+1))+tuple(range(-d,0)))


def moment(labels,b):
    distinct = list(dict.fromkeys(labels))
    signs = tuple((-1)**bin(i&j).count("1") for i in distinct for j in distinct)
    return gaussian(tuple(distinct.index(i) for i in labels),signs,b)


def classical(labels,b):
    total = 0.
    for s in (-1,1):
        r = 1+s*sqrt(b)
        w = 1+2*s*sqrt(b)
        x = w/(sqrt(w+1/w**2)+1/w)
        y = w/x
        assert r>x>0
        def raw(k):
            return (y*(r-x)**k+x*(r+y)**k)/(x+y)
        total += prod(raw(labels.count(i)) for i in set(labels))/2
    return total


def test(n,mu):
    b = (1+mu)/(n*mu)
    if b < .25:
        for key in [(0,),(0,1),(0,0),(0,0,0),(0,0,1),(0,1,2)]:
            assert isclose(moment(key,b),classical(key,b),abs_tol=1e-10)
    def cross(t,s):
        return sum(moment((i,i^t,j,j^s),b)
                   for i in range(n) for j in range(n))/n**2
    score = cross(1,1)+cross(2,2)-2*cross(1,2)
    assert isclose(score,-8/(n*mu)**2+4/n+8/n**2,abs_tol=1e-10)
    return score


for n in [32,64,128]:
    mu = 1/sqrt(n)
    score = test(n,mu)
    assert score<0
    print("modes",n,"fourth-order score",score)
    for eta in [1.,.01]:
        q = 1-1/(4*(1+eta*sqrt(n)))
        qq = 1-eta+eta*q
        mu2 = qq**2*mu/(1+(1-qq**2)*mu)
        z = (1+(1-qq**2)*mu)**(-n/2)
        tilted = z*(q*mu2/(qq*mu))**4*test(n,mu2)
        assert tilted < -1/(1000*n)
# A false extension to arbitrary brightness would miss this sign change.
assert test(32,1.) > 0
