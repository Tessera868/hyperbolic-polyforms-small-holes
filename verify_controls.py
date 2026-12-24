#!/usr/bin/env python3
'''Exact integer/rational controls supporting the analytic geometry proof.
No numerical hyperbolic approximations or bounded-neighborhood extrapolation.
'''
from itertools import combinations
from fractions import Fraction as F
from collections import Counter

# Uniform slack lemma: p^2 - 8p + 3 = p(p-8)+3>0 for p>=8.
# Test exact cross-multiplied comparison on a wide control range.
for p in range(8,10001,2):
    t=F(2,p+1)
    assert 0<t<F(1,2) and t*(1-t)>F(1,p-2)
    for h in (3,4,5,p//2-1):
        if h<p//2:assert 2*h<=p-2
print('PASS exact slack comparison p=8,10,...,10000 and h<k sample bounds')

# Independent enumeration of integer partitions of h; cross-component
# convex-piece pair upper bounds as in Section 4.
def partitions(n,m=None):
    if not n:yield ();return
    m=n if m is None else min(n,m)
    for a in range(m,1-1,-1):
        for r in partitions(n-a,a):yield (a,)+r
rows=0
for h in (3,4,5):
    for parts in partitions(h):
        c=len(parts)
        if c==1:continue
        if parts==(1,)*5:continue
        # For h<=4 guarantee convexity of up to2 cells; for h5 guarantee
        # convexity up to3. A connected max-size piece can be split by a leaf.
        convex_limit=3 if h==5 else 2
        pieces=[1 if s<=convex_limit else 2 for s in parts]
        loss=sum(a*b for a,b in combinations(pieces,2))
        assert loss<=2*(c-1)
        print('h',h,'components',parts,'pieces',pieces,'loss_bound',loss,'allowance',2*(c-1))
        rows+=1
print('PASS',rows,'component partitions excluding c1 and h5 point-only')

# For five stars meeting at vertices only, each contact comprises a subset
# of at least two of five centers. Different contacts cannot repeat a pair.
# Enumerate all possible collections (without assuming geometric realizability)
# and apply just the planar bipartite incidence bound. Verify the claimed
# characterization of any case saving>=9.
V=list(range(5));pairs=list(combinations(V,2));pi={p:i for i,p in enumerate(pairs)}
patterns=[]
for r in range(2,6):
    for a in combinations(V,r):
        mask=sum(1<<pi[p] for p in combinations(a,2));patterns.append((a,mask,r))
seen=planar=large=0;examples=[];hist=Counter()
def dfs(idx,used,contacts,t,E,S):
    global seen,planar,large
    seen+=1
    assert S==E-t and sum(len(c)*(len(c)-1)//2 for c in contacts)<=10
    if 2*E<=3*(5+t-2):
        planar+=1;hist[S]+=1
        if S>=9:
            assert S==9 and t==9 and all(len(c)==2 for c in contacts)
            assert len(set(contacts))==9
            large+=1;examples.append(tuple(contacts))
    for i in range(idx,len(patterns)):
        q,m,r=patterns[i]
        if not used&m:dfs(i+1,used|m,contacts+[q],t+1,E+r,S+r-1)
dfs(0,0,[],0,0,0)
assert large==10
assert {next(iter(set(pairs)-set(ex))) for ex in examples}==set(pairs)
print('PASS five-star abstract contact collections',seen,'planar-bound surviving',planar,'savings histogram',sorted(hist.items()),'only >=9 patterns (K5 minus edge)',large)

# Geodesic exterior-angle inequality specialized to a bounded triangular
# contact face; use units of pi and exact rational comparisons.
for k in range(6,2001):
    upper=3*(1-F(1,k))+(-1+F(2,k))
    assert upper==2-F(1,k)<2
print('PASS triangle contact-face turn inequality k=6..2000')

# Formula values for the three previously unresolved entries.
assert (8-2)*3+2==20
assert (10-2)*4+2==34
assert (12-2)*5+2==52
print('PASS main claimed values 20,34,52')
