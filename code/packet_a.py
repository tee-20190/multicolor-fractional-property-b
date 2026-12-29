"""Direct permutations, edge masks and independent fixed-size row choices."""
from itertools import permutations, combinations, product
from math import prod, comb


def loads(d,b,n):
    # The last vertex in degree order is eligible on every test.
    tests = [m for m in range(1<<n) if m>>(n-1) and m.bit_count()>=2]
    cost = [sum(6//((f.bit_count()+1)//2) for f in tests if f&x==f)
            for x in range(1<<n)]
    table = [0]*(1<<n)
    for order in permutations(range(n)):
        cols = [0]*d
        for i,ticket in enumerate(order):
            for j in range(b):
                cols[(ticket+j)%d] |= 1<<i
        if any(mask.bit_count()!=b*n//d for mask in cols):
            raise ArithmeticError("cyclic column size")
        for x in range(1<<n):
            table[x] += sum(cost[x|mask] for mask in cols)
    for x,a in enumerate(table):
        if any(table[x|1<<i]<a for i in range(n)):
            raise ArithmeticError("load is not increasing")
    return table


def derive():
    output=[]
    for d in (2,3):
        for b in range(1,d):
            for n in (d,2*d):
                table = loads(d,b,n)
                for T in (2,3,4):
                    for L in range(1,T):
                        options=list(combinations(range(T),L))
                        mass=one=both=joint=0
                        for assignment in product(options,repeat=n):
                            packet=[0]*T
                            for v,row in enumerate(assignment):
                                for j in row:
                                    packet[j]|=1<<v
                            values=[table[x] for x in packet]
                            mass += 1
                            one += values[0]
                            both += values[0]*values[1]
                            joint += prod(values)
                        if mass!=comb(T,L)**n or both*mass>one**2 or joint*mass**(T-1)>one**T:
                            raise ArithmeticError("fixed budget inequality")
                        # Positive control for detecting an invalid coupling.
                        # Every row now toggles all packets together.
                        bad=bad_one=0
                        for x,h in enumerate(table):
                            w=L**x.bit_count()*(T-L)**(n-x.bit_count())
                            bad += w*h**T
                            bad_one += w*h
                        if bad_one*mass!=one*T**n or bad*mass**T<=one**T*T**n:
                            raise ArithmeticError("positive correlation undetected")
                        output.append([mass,one,both,joint,bad,sum(table),
                                       sum((x+1)*v for x,v in enumerate(table))])
    return output


def accept(cert,actual):
    if cert!=actual:
        raise ValueError("packet A mismatch")

