"""Enumerate centered Wick pairings of eight operators, including repeated ports."""
def pairings(left):
    if not left:
        yield ()
        return
    i=left[0]
    for j in left[1:]:
        if j==i+4:
            continue
        for pairs in pairings([k for k in left if k not in (i,j)]):
            yield ((i,j),)+pairs
terms=[]
for p in pairings(list(range(8))):
    normal=[(i,j-4) for i,j in p if i<4<=j]
    anomalous=[(i%4,j%4) for i,j in p if (i<4)==(j<4)]
    terms.append((normal,anomalous))
def sign(x,y):
    return (-1)**((x&y).bit_count())
n,b=32,1/8
a={8:.5,14:.5,16:-.5,22:-.5}
assert sum(a.values())==0
for i in range(0,n,2):
    assert sum(sign(i,j)*v for j,v in a.items())==-4*a.get(i,0)
def moment(t,u):
    total=0
    for i in range(n):
        for j in range(n):
            z=[i,i^t,j,j^u]
            for normal,anom in terms:
                if any(z[x]!=z[y] for x,y in normal):
                    continue
                weight=b**(len(anom)//2)
                for x,y in anom:
                    weight*=sign(z[x],z[y])
                total+=weight
    return total/n**2
def square(coeff):
    return sum(c*h*moment(t,u) for t,c in coeff.items() for u,h in coeff.items())
x=square(a)
y=square({2:1,4:-1})
assert x==(2+8*b)/n-2*b*b*4==-1/32
assert y==1/16
print('collective',x,'two shifts',y)
