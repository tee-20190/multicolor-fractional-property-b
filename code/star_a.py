"""Route A. Enumerate all b-set outcomes, marked paths, and tiny graphs."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb


def laws(r,b):
    q = F(b,r)
    h = F(1,100*r**3)
    theta = min(q,1-q)/(4*r)
    z = (1+F(1,10*r))*h
    u = q-(r-1)*h
    hub = r-1
    leaves = set(range(hub))
    fixed_hub = u - hub*theta/2
    fixed_leaf = 1-hub*(theta+z)-fixed_hub
    output=[]
    for i in leaves:
        for body in combinations(sorted(leaves-{i}), b-1):
            block=set(body)
            w=F(1,comb(r-2,b-1))
            output.append((block|{i},i,None,theta*w/2))
            output.append((block|{hub},i,None,theta*w/2))
            output.append((block|{i},None,i,z*w))
    for flag,p in ((0,fixed_leaf),(1,fixed_hub)):
        bodies=list(combinations(sorted(leaves),b-flag))
        for body in bodies:
            output.append((set(body)|({hub} if flag else set()),None,None,p/len(bodies)))
    if sum(x[3] for x in output)!=1 or min(x[3] for x in output)<=0:
        raise ArithmeticError("A: inconsistent fixed mass")
    atoms={}
    marks=[{}, {}, {}]
    for s,arm,reserve,mass in output:
        if len(s)!=b:
            raise ArithmeticError("A: size")
        atoms[tuple(sorted(s))]=atoms.get(tuple(sorted(s)),0)+mass
        for group,tag in enumerate((0,hub,hub)):
            if tag not in s and not (group==2 and reserve is not None):
                continue
            key=(int(arm==0),int(reserve==0 if group==0 else reserve is not None))
            marks[group][key]=marks[group].get(key,0)+mass
    for s in combinations(range(r),b):
        expected = u/comb(hub,b-1) if hub in s else (1-u)/comb(hub,b)
        if atoms[s]!=expected:
            raise ArithmeticError("A: no exchangeability")
    vals = [q+h,u,u+hub*z]
    row=[]
    den=1000*r**4
    for single,p in zip(marks,vals):
        if sum(single.values())!=p or single[(1,0)]!=theta/2:
            raise ArithmeticError("A: wrong marginal")
        dist = {(0,0):F(1)}
        for _ in range(5):
            here={}
            for (a,c),prev in dist.items():
                for (x,y),wt in single.items():
                    key = (a+x,c+y)
                    here[key]=here.get(key,0)+wt*prev
            dist=here
        if sum(dist.values())!=p**5:
            raise ArithmeticError("A: target probability")
        if sum(k*v for (k,_),v in dist.items())!=5*theta*p**4/2:
            raise ArithmeticError("A: conditional own-arm count")
        for k in range(6):
            for l in range(6-k):
                val=dist.get((k,l),F(0))*den**5
                if val.denominator!=1:
                    raise ArithmeticError("A: denominator")
                row.append(val.numerator)
    return row


def correction(r,b,v):
    hub=r-1
    choices=[]
    for s in combinations(range(r),b):
        choices.append((s,None))
        if hub not in s:
            choices.extend((s,x) for x in s)
    d,z=divmod(v*b,r)
    goals=set(permutations([d+1]*z+[d]*(r-z)))
    stats=[0]*6
    for state in product(choices,repeat=v):
        counts=[sum(i in colours for colours,_ in state) for i in range(r)]
        reserves=[[j for j,(_,own) in enumerate(state) if own==i] for i in range(hub)]
        init={j for j,(s,_) in enumerate(state) if hub in s}
        possible=init.union(*reserves)
        for goal in goals:
            diff=[counts[i]-goal[i] for i in range(hub)]
            if any(a<0 or a>len(rr) for a,rr in zip(diff,reserves)):
                continue
            slack=min(len(rr)-a for a,rr in zip(diff,reserves))
            plans=[set().union(*p) for p in product(*(combinations(rr,a) for rr,a in zip(reserves,diff)))]
            pairs=[set(pair) for pair in combinations(range(v),2)]
            for mask in range(1<<len(pairs)):
                graph=[e for i,e in enumerate(pairs) if mask>>i&1]
                if any(e<=init for e in graph):
                    continue
                risky=[e for e in graph if e<=possible]
                if len(risky)>slack:
                    continue
                hold={min(e-init) for e in risky}
                valid=protected=0
                for plan in plans:
                    safe=not any(e<=init|plan for e in graph)
                    valid += safe
                    if plan&hold:
                        continue
                    protected+=1
                    updated=[set(s) if j not in plan else (set(s)-{own})|{hub}
                             for j,(s,own) in enumerate(state)]
                    if not safe or any(len(s)!=b for s in updated):
                        raise ArithmeticError("A: invalid withholding")
                    if tuple(sum(i in s for s in updated) for i in range(r))!=goal:
                        raise ArithmeticError("A: quota mismatch")
                if not protected:
                    raise ArithmeticError("A: missing correction")
                for k,entry in enumerate((1, any(diff), bool(risky),len(risky),valid,protected)):
                    stats[k]+=entry
    return stats


def derive():
    return ([laws(r,b) for r in range(2,9) for b in range(1,r)]
            + [correction(r,b,v) for r in (2,3) for b in range(1,r) for v in range(1,5)])


def accept(cert,values):
    if cert!=values:
        raise ValueError("star A")

