"""Route B. Stopped three-answer recursion, prefix counting, finite differences."""
from fractions import Fraction
from itertools import product, combinations
from math import prod


def pack(entries):
    parts = []
    for x in entries:
        parts.extend([x.numerator,x.denominator])
    return parts


def query_records():
    claims = ((0,1),(0,1,2),(2,3),(1,2,3,4),(3,4))
    edges = ((0,3),(1,4),(2,3,4),(0,1,3),(0,1))
    weights = [1,3,5,7,11]
    result = []
    for d,b,c in ((4,2,3),(4,1,2),(6,2,3)):
        for barrier in (8,4,1):
            total = [Fraction() for _ in range(4)]
            mixed = [[Fraction() for _ in edges] for _ in claims]
            check = [Fraction() for _ in claims]

            def rec(history, mass, cost, active):
                scores = [(sum(v for f,v in zip(claims,active) if x in f),-x)
                          for x in range(5) if x not in history]
                v,minus = max(scores,default=(0,0))
                W = Fraction(v,27+sum(active))
                if 20*W>1 and (cost+W**2)*barrier<=1:
                    x = -minus
                    for branch,weight in enumerate((b,c-b,d-c)):
                        updated = [raw if x not in f else (raw*Fraction(d,d-b) if branch else 0)
                                   for raw,f in zip(active,claims)]
                        rec({**history,x:branch},mass*Fraction(weight,d),cost+W**2,updated)
                    return
                total[0] += mass*len(history)
                total[1] += mass*cost
                total[2] += mass*bool(history)
                for i,f in enumerate(claims):
                    full = mass*active[i]
                    check[i] += full
                    if len(set(f).intersection(history))==1:
                        total[3] += full
                    for j,e in enumerate(edges):
                        both = set(e).intersection(history)
                        if both.intersection(f) and all(history[z]<2 for z in both):
                            mixed[i][j] += full*Fraction(d,c)**len(both)/weights[i]
            rec({},Fraction(1),Fraction(),weights)
            row = [value for block in mixed for value in block]
            if check!=weights or any(v*c*(d-b)>d*(c-b) for v in row):
                raise ArithmeticError("B: contact tilt")
            result.append(pack(total+[sum(row),sum(sum(row[j:]) for j in range(len(row))), max(row)]))
    return result


def rank_records():
    # The only singleton links for a target of size 2 or 3 are
    # 0 linked to 3, 1 linked to 4 and 2 linked to the pair 3,4.
    ledger = []
    for d,b,c,h in ((4,1,2,3),(4,1,3,4),(6,2,3,5),(6,1,3,6)):
        for t in [2,3]:
            valid = reject = total = count = arith = suffix = 0
            for ranks in product(range(d),repeat=5-t):
                left,right = ranks[-2:]
                req = (left+1,right+1,max(left,right)+1)
                widths = [h-max(b,min(u,c)) for u in req[:t]]
                count += prod(widths)
                arith += sum(v**t for v in widths)
                # Targets past c are indistinguishable for the prefix.
                for pref in product(range(c+1),repeat=t):
                    levels = pref + ranks
                    ok = not ((levels[0]<b and levels[3]<b)
                              or (levels[1]<b and levels[4]<b)
                              or max(levels[2],levels[3],levels[4])<b
                              or max(levels[0],levels[1])<b)
                    state = 0
                    for a in range(c):
                        for x in range(5):
                            if levels[x]==a:
                                trial = state | (1<<x)
                                if all(trial&edge!=edge for edge in (9,18,28,11,3)):
                                    state=trial
                    future = pref.count(c)
                    w=(d-c)**future
                    total += w
                    valid += ok*w
                    m = (state&((1<<t)-1)).bit_count()
                    if ok and m==0:
                        if any(v<w0 for v,w0 in zip(pref,req) if v<c):
                            raise ArithmeticError("B: earlier contact")
                        reject += (h-c)**future
                    suffix += w*(h-c)**(t-m)
            if reject>count or t*count>arith:
                raise ArithmeticError("B: rank counts")
            ledger.append([total,valid,reject,count,arith*d**t,suffix])
    return ledger


def capped():
    family = [(0,1),(0,1,2),(2,3),(1,2,3,4),(3,4),(0,1,2),(2,4),(0,3)]
    copies = [set(f)|{100+4*i+j for j in range(4-len(f))} for i,f in enumerate(family)]
    def phi(u):
        return Fraction(u*u,4+u)
    def drop(a,x):
        return phi(len(a))-phi(sum(x not in copies[i] for i in a))
    def index(a):
        return 1+sum(2**i for i in a)
    gamma={}
    for k in range(9):
        for a in combinations(range(8),k):
            support = set().union(*(copies[i] for i in a))
            gamma[a] = sum((drop(a,x) for x in support),Fraction())-4*phi(k)
    declines = 0
    for a,base in gamma.items():
        for j in range(len(a)+1):
            for sub in combinations(a,j):
                if gamma[sub]>2*base:
                    raise ArithmeticError("B: bad family growth")
                declines += gamma[sub]>base
    out = [pack([sum(gamma.values()),max(gamma.values()),declines,
                 sum(index(k)*v for k,v in gamma.items())])]
    for m,n in ((1,3),(1,2),(3,5)):
        t0 = t1 = g = delta = Fraction()
        for j in range(6):
            for ranks in combinations(range(5),j):
                weight = Fraction(m**j*(n-m)**(5-j),n**5)
                a = tuple(i for i,f in enumerate(family) if all(x in ranks for x in f))
                t0 += weight*phi(len(a))
                t1 += weight*sum(drop(a,x) for x in ranks)
                g += weight*gamma[a]
                delta += weight*sum(drop(a,x) for i in a for x in copies[i] if x>4)
        if g != t1-4*t0+delta:
            raise ArithmeticError("B: padded identity")
        out.append(pack([t0,t1,g,delta]))
    return out


def histories():
    records = [[0]*6 for _ in range(4)]
    # Enumerate possible final contact and its earlier contacts, leaving
    # the suffix of contact bits arbitrary.
    for digits in range(3**5):
        s=0
        ranks=[]
        for i in range(5):
            s += (1+digits%3)**2
            digits //=3
            ranks.append(s-1)
        for stop in range(1,5):
            for count in range(1,stop+1):
                for subset in combinations(ranks[:stop],count):
                    vals = [0]*6
                    for val in subset:
                        level = (ranks[stop]^val).bit_length()
                        vals[6-level] += 1
                    if sum(vals)!=count:
                        raise ArithmeticError("B: broken partition")
                    v = next(i for i in range(6) if 2*(i+1)**2*vals[i]>=count)
                    records[count-1][v] += 2**(4-stop)
    return records


def derive():
    return query_records()+rank_records()+capped()+histories()


def accept(given, correct):
    for row,ref in zip(given,correct,strict=True):
        if any(not isinstance(u,int) or u-v for u,v in zip(row,ref,strict=True)):
            raise ValueError("transfer B mismatch")

