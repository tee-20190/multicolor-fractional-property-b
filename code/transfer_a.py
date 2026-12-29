"""Route A. Weighted masks, rank tuples, direct caps and dyadic descent."""
from fractions import Fraction as R
from itertools import product
from math import prod


def vector(*values):
    return [v for x in values for v in (x.numerator,x.denominator)]


def queries():
    # Ranks below l or above l suffice. Integrate the early test given
    # the complete bit vector. Five targets, unequal starting weights.
    targets = (3, 7, 12, 30, 24)
    edges = (9,18,28,11,3)
    weights = (1,3,5,7,11)
    rows = []
    for den,l,y in ((4,2,3),(4,1,2),(6,2,3)):
        for cap in (R(1,8),R(1,4),R(1)):
            norm = R(den,den-l)
            a,b,c,d = [R(0)]*4
            first = [R(0)]*25
            single = [R(0)]*5
            for answers in range(32):
                pos = answers.bit_count()
                mass = R((den-l)**pos*l**(5-pos),den**5)
                visited = 0
                Q = R()
                while True:
                    factors = [0 if visited&f&~answers else norm**((visited&f).bit_count())
                               for f in targets]
                    current = [w*t for w,t in zip(weights,factors)]
                    score = [sum(v for f,v in zip(targets,current) if x&f)
                             if x&visited==0 else 0 for x in (1,2,4,8,16)]
                    W = max(score)/(R(27)+sum(current))
                    if W<=R(1,20) or Q+W*W>cap:
                        break
                    visited |= 1<<score.index(max(score))
                    Q += W*W
                a += mass*visited.bit_count()
                b += mass*Q
                c += mass*int(bool(visited))
                for i,(f,t) in enumerate(zip(targets,factors)):
                    single[i] += mass*t
                    d += mass*t*weights[i]*int((visited&f).bit_count()==1)
                    for j,e in enumerate(edges):
                        if not e&f&visited:
                            continue
                        early = R(y-l,den-l)**((e&answers).bit_count())
                        first[5*i+j] += mass*t*early*R(den,y)**e.bit_count()
            rho = R(den*(y-l),y*(den-l))
            if single!=[1]*5 or max(first)>rho:
                raise ArithmeticError("A: stopped contact bound")
            rows.append(vector(a,b,c,d,sum(first),sum((i+1)*z for i,z in enumerate(first)),max(first)))
    return rows


def boxes():
    edges = [{0,3},{1,4},{2,3,4},{0,1,3},{0,1}]
    rows = []
    for den,l,a,end in ((4,1,2,3),(4,1,3,4),(6,2,3,5),(6,1,3,6)):
        for n in (2,3):
            target = set(range(n))
            summary = [0]*6
            for ranks in product(range(den),repeat=5):
                first = min(max(ranks[i] for i in e) for e in edges)
                accepted = set()
                for i in sorted(range(5),key=lambda x:(ranks[x],x)):
                    if ranks[i]<a and not any(e<=accepted|{i} for e in edges):
                        accepted.add(i)
                eligible = first>=l and max(ranks[:n])<end and not target&accepted
                bounds = []
                for x in range(n):
                    ready = [max(ranks[i]+int(i>x) for i in e-{x})
                             for e in edges if e&target=={x}]
                    bounds.append(max(l,min([a]+ready)))
                inside = all(bounds[i]<=ranks[i]<end for i in range(n))
                if eligible and not inside:
                    raise ArithmeticError("A: missing rejection witness")
                terms = (1, first>=l, eligible, inside, sum((end-z)**n for z in bounds),
                         (end-a)**(n-len(accepted&target)))
                summary = [x+y for x,y in zip(summary,terms)]
            if n*summary[3]*den**n>summary[4]:
                raise ArithmeticError("A: box AM-GM")
            rows.append(summary)
    return rows


def gamma():
    edges = (3,7,12,30,24,7,20,9)
    values = []
    for mask in range(256):
        u = mask.bit_count()
        counts = [sum((mask>>j)&1 for j,e in enumerate(edges) if e>>i&1)
                  for i in range(5)]
        counts += [1]*(4*u-sum(counts))
        values.append(sum(R(4*x*(u-x),(4+u)*(4+u-x)) for x in counts))
    strict = 0
    for lo,hi in product(range(256),repeat=2):
        if lo&~hi:
            continue
        if values[lo]>2*values[hi]:
            raise ArithmeticError("A: gamma bound")
        strict += values[lo]>values[hi]
    rows=[vector(sum(values),max(values),strict,sum((i+1)*x for i,x in enumerate(values)))]
    for p in (R(1,3),R(1,2),R(3,5)):
        f,df,g,pad = (R(0),)*4
        for v in range(32):
            t = v.bit_count()
            prob = p**t*(1-p)**(5-t)
            active = sum(1<<j for j,e in enumerate(edges) if not e&~v)
            u = active.bit_count()
            dummies = sum(4-e.bit_count() for e in edges if not e&~v)
            term = prob*R(u*u,4+u)
            f += term
            df += term*(t-(5-t)*p/(1-p))
            g += prob*values[active]
            pad += prob*dummies*(R(u*u,4+u)-R((u-1)**2,3+u))
        if df-4*f+pad != g:
            raise ArithmeticError("A: derivative identity")
        rows.append(vector(f,df,g,pad))
    return rows


def dyadic():
    stats = [[0]*6 for _ in range(4)]
    for steps in product((1,4,9),repeat=5):
        path = [sum(steps[:i+1]) for i in range(5)]
        for mask in range(32):
            contact = [z for i,z in enumerate(path) if mask>>i&1]
            for j,pivot in enumerate(contact):
                if not j:
                    continue
                left,right=0,64
                earlier=0
                for v in range(1,7):
                    middle = (left+right)//2
                    if pivot>middle:
                        hit = sum(left<x<=middle for x in contact)
                        earlier += hit
                        if 2*v*v*hit>=j:
                            if earlier>j:
                                raise ArithmeticError("A: premature overrun")
                            stats[j-1][v-1] += 1
                            break
                        left=middle
                    else:
                        right=middle
                else:
                    raise ArithmeticError("A: missing dyadic sibling")
    return stats


def derive():
    return queries()+boxes()+gamma()+dyadic()


def accept(given, correct):
    if given!=correct:
        raise ValueError("transfer A mismatch")

