"""Route B. Clear denominators, multinomial counts, closed graph sums."""
from itertools import product
from math import comb,prod


def marked(a,k):
    # Units 1/(1000 a^4).
    D = 1000*a**4
    base = k*1000*a**3
    h = 10*a
    reserve = 10*a+1
    coin = 125*a**2*min(k,a-k)
    leaf = base+h
    hub = base-(a-1)*h
    fixed_hub = hub-(a-1)*coin
    fixed_leaf = D-hub-(a-1)*(coin+reserve)
    if min(fixed_leaf,fixed_hub)<=0:
        raise ArithmeticError("B: fixed masses")
    # Double-count incidences at one leaf across all event types.
    from_arms = coin+(2*coin+reserve)*(k-1)+reserve
    if (a-1)*(leaf-from_arms)!=fixed_hub*(k-1)+fixed_leaf*k:
        raise ArithmeticError("B: marginal mismatch")
    if (a-1)*leaf+hub!=k*D:
        raise ArithmeticError("B: size identity")
    row=[]
    for total,ticket in [(leaf,reserve),(hub,0),(base+a-1,(a-1)*reserve)]:
        if total<coin+ticket:
            raise ArithmeticError("B: category mass")
        table = [[comb(5,i)*comb(5-i,j)*coin**i*ticket**j*(total-coin-ticket)**(5-i-j)
                  for j in range(6-i)] for i in range(6)]
        for i,sub in enumerate(table):
            if sum(sub)!=comb(5,i)*coin**i*(total-coin)**(5-i):
                raise ArithmeticError("B: arm marginal")
            row.extend(sub)
    return row


def correction(a,k,n):
    # Bit 0 is the hub. A state has an initial mask and possibly a
    # single removable leaf bit. Enumerate quotas by their upper bits.
    leaves=[1<<j for j in range(1,a)]
    alphabet=[]
    for mask in range(1<<a):
        if mask.bit_count()!=k:
            continue
        alphabet.append((mask,0))
        if not mask&1:
            alphabet.extend((mask,z) for z in leaves if mask&z)
    ledger=[0]*6
    for points in product(alphabet,repeat=n):
        start=sum(x&1 for x,y in points)
        eligible=start+sum(y!=0 for x,y in points)
        free=2**(comb(n,2)-comb(eligible,2))
        candidate=comb(eligible,2)-comb(start,2)
        for upper in range(1<<a):
            if upper.bit_count()!=n*k%a:
                continue
            numbers={bit:sum(bool(x&bit) for x,y in points)-n*k//a-bool(upper&bit)
                     for bit in leaves}
            needed=n*k//a+(upper&1)-start
            if min(numbers.values())<0 or needed!=sum(numbers.values()):
                continue
            spare=min(sum(y==bit for _,y in points)-numbers[bit] for bit in leaves)
            if spare<0:
                continue
            allowed=comb(eligible,2)-comb(start+needed,2)
            ways=prod(comb(sum(y==bit for _,y in points),numbers[bit]) for bit in leaves)
            hist=[]
            for plan in range(1<<n):
                if plan.bit_count()!=needed:
                    continue
                if any(sum(y==bit for j,(x,y) in enumerate(points) if plan>>j&1)!=z
                       for bit,z in numbers.items()):
                    continue
                # A switched reserve cannot be the first reserve of any
                # chosen risky pair. Count disallowed pairs by that index.
                loss=sum(start+sum(yy!=0 for xx,yy in points[j+1:])
                         for j in range(n) if plan>>j&1)
                hist.append(candidate-loss)
            if len(hist)!=ways:
                raise ArithmeticError("B: plan count")
            for m in range(min(spare,candidate)+1):
                count=comb(candidate,m)*free
                safe=comb(allowed,m)*ways*free
                withheld=sum(comb(t,m) for t in hist)*free
                if not count<=withheld<=safe:
                    raise ArithmeticError("B: settlement totals")
                ledger[0]+=count
                ledger[1]+=count*(needed>0)
                ledger[2]+=count*(m>0)
                ledger[3]+=m*count
                ledger[4]+=safe
                ledger[5]+=withheld
    return ledger


def derive():
    records=[]
    for a in range(2,9):
        for b in range(1,a):
            records.append(marked(a,b))
    for a,b in ((2,1),(3,1),(3,2)):
        records.extend(correction(a,b,n) for n in (1,2,3,4))
    return records


def accept(cert,values):
    for row,ref in zip(cert,values,strict=True):
        for x,y in zip(row,ref,strict=True):
            if type(x)!=int or x-y:
                raise ValueError("star B mismatch")

