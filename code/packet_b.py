"""Hypergeometric columns and row-coefficient recursion."""
from math import comb, factorial
from itertools import product


def weight(d,b,n,num,last):
    # num boosted ordinary vertices, last tells whether the final vertex
    # is boosted. Sum by size and number of vulnerable ordinary positions.
    fixed=n*b//d
    total=0
    for k in range(1,n):
        for miss in range(k+1):
            ways=comb(n-1-num,miss)*comb(num,k-miss)
            j=miss+1-last
            if j>fixed:
                continue
            perm=factorial(fixed)//factorial(fixed-j)*factorial(n-j)
            total += ways*d*perm*(6//((2+k)//2))
    return total


def coefficient_counts(T,L,n):
    states={(0,)*T:1}
    types=[v for v in product((0,1),repeat=T) if sum(v)==L]
    for i in range(n-1):
        nxt={}
        for state,mult in states.items():
            for bit in types:
                dest=tuple(v+w for v,w in zip(state,bit))
                nxt[dest]=nxt.get(dest,0)+mult
        states=nxt
    return states,types


def derive():
    ans=[]
    for d,b in ((2,1),(3,1),(3,2)):
        for n in (d,2*d):
            score={(i,v):weight(d,b,n,i,v) for i in range(n) for v in [0,1]}
            s=t=0
            for (m,last),z in score.items():
                ways=comb(n-1,m)
                s+=ways*z
                total_index=ways*(1+last*2**(n-1))
                if m:
                    total_index+=comb(n-2,m-1)*(2**(n-1)-1)
                t+=total_index*z
            for T,L in ((2,1),(3,1),(3,2),(4,1),(4,2),(4,3)):
                states,patterns=coefficient_counts(T,L,n)
                mass=comb(T,L)**n
                check=first=pair=joint=0
                for row in patterns:
                    for state,ways in states.items():
                        nums=[score[key] for key in zip(state,row)]
                        term=ways
                        for z in nums:
                            term*=z
                        check+=ways
                        first+=ways*nums[0]
                        pair+=ways*nums[0]*nums[1]
                        joint+=term
                reference=positive=0
                for (m,last),z in score.items():
                    k=m+last
                    w=comb(n-1,m)*L**k*(T-L)**(n-k)
                    reference+=w*z
                    positive+=w*z**T
                if mass!=check or first*T**n!=reference*mass:
                    raise ArithmeticError("marginal mismatch")
                if pair*T**(2*n)>mass*reference**2 or joint*T**(n*T)>mass*reference**T:
                    raise ArithmeticError("incorrect product order")
                if positive*T**(n*(T-1))<=reference**T:
                    raise ArithmeticError("unexpected shared-row sign")
                ans.append([mass,first,pair,joint,positive,s,t])
    return ans


def accept(cert,actual):
    for a,b in zip(cert,actual,strict=True):
        for x,y in zip(a,b,strict=True):
            if type(x)!=int or x!=y:
                raise ValueError("packet B mismatch")

