"""Finite checks for the coloring, cap and hidden-label corrections."""
from fractions import Fraction as F
from itertools import product
from math import comb, exp


def tail(n, p, first):
    return sum(comb(n, j)*p**j*(1-p)**(n-j) for j in range(first,n+1))


group = [0,1,1,2,0,3,3,2]
colors = list(product(range(2), repeat=4))
for i in range(4):
    for j in range(4,8):
        count = sum(c[group[i]] == 0 and c[group[j]] == 1 for c in colors)
        assert 4*count == len(colors)*int(group[i] != group[j])
# Coloring individual sites would wrongly retain a within-group pair.
wrong = sum(c[0] == 0 and c[4] == 1 for c in product(range(2), repeat=8))
assert group[0] == group[4] and 4*wrong == 256
for b in (1,2,3,5,8):
    for alpha in (F(1,4),F(1,2),F(1)):
        n = 48
        k = 256*((alpha*n+b-1)//b)
        r = alpha / (4*k)
        left = sum(s*s*comb(n,s)*r**s*(1-r)**(n-s) for s in range(b+1,n+1))
        right = 2*n*(n-1)*r*r*tail(n-2,r,b-1)
        assert left <= right
        assert 4*k*left/n <= F(1,512)
        over = tail(n,alpha/4,int(alpha*n)+1)
        assert float(over) <= (exp(1)/4)**float(alpha*n) < 0.05
print("All pair masks and 15 binomial cases passed.")
