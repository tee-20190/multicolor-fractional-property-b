"""Stress tests for packet monotonicity and negative dependence.

In each packet use one block of n=d or 2d vertices sorted by decreasing
degree, and test every subset F of size at least two containing vertex n.
For each fully covered column the candidate loss at n has probability
1/ceil(|F|/2). We test the sum of those probabilities, averaged over
base permutations conditional on boost set x, times 6*n!, denoted H(x).
It is a load, not the probability of at least one deletion.

Rows ordered by (d,b,n,T,L). Columns are number M of row assignments,
sums of H(first), H(first)*H(second), and product of all T loads over
the M assignments, then the joint expectation times T**n when boosts
are identically coupled across packets for each vertex, and finally
sum H(x) and sum (x+1)H(x) over the bit masks. The shared-row model
must reverse the desired product inequality. This is the substantive
bad-law test, separate from entrywise integrity mutations below.
"""
import packet_a
import packet_b


DATA = [
    [4, 48, 288, 288, 864, 48, 156],
    [9, 72, 288, 0, 20736, 48, 156],
    [9, 144, 2016, 20736, 62208, 48, 156],
    [16, 96, 288, 0, 456192, 48, 156],
    [36, 432, 4320, 124416, 1492992, 48, 156],
    [16, 288, 4896, 995328, 3110400, 48, 156],
    [16, 10656, 5218560, 5218560, 9075456, 10656, 114912],
    [81, 37584, 14155776, 4565569536, 19698951168, 10656, 114912],
    [81, 72576, 59598720, 42475622400, 88160099328, 10656, 114912],
    [256, 95616, 30640896, 2286642659328, 30511035334656, 10656, 114912],
    [1296, 863136, 523231488, 136636119613440, 159016722628608, 10656, 114912],
    [256, 261504, 256331520, 203220099072000, 476823006167040, 10656, 114912],
    [8, 828, 36288, 36288, 141264, 828, 5166],
    [27, 1674, 49248, 559872, 40013352, 828, 5166],
    [27, 4104, 521316, 43565040, 195325344, 828, 5166],
    [64, 2808, 62208, 0, 9915823008, 828, 5166],
    [216, 22356, 1850688, 3895029504, 54301985280, 828, 5166],
    [64, 11448, 1890864, 31177872000, 156567714912, 828, 5166],
    [64, 3807360, 117831905280, 117831905280, 364830635520, 3807360, 170709120],
    [729, 23859360, 499105981440, 7915112734556160, 133854582235299840, 3807360, 170709120],
    [729, 71292960, 5842942387200, 340902780397977600, 1507376846417264640, 3807360, 170709120],
    [4096, 93795840, 1535522365440, 230324340090281656320, 30336479075011974266880, 3807360, 170709120],
    [46656, 2775565440, 136421231408640, 157057976196096007864320, 429450216509888570327040, 3807360, 170709120],
    [4096, 500221440, 56199053905920, 450303325879057514496000, 2517113187414948605460480, 3807360, 170709120],
    [8, 1368, 206064, 206064, 261792, 1368, 7200],
    [27, 3726, 472392, 55742256, 107652888, 1368, 7200],
    [27, 5508, 1081836, 201553920, 278291376, 1368, 7200],
    [64, 7776, 889056, 10047462912, 32985558720, 1368, 7200],
    [216, 36936, 6065280, 142307145216, 95499606528, 1368, 7200],
    [64, 14112, 3055968, 133214544000, 195724392768, 1368, 7200],
    [64, 7441920, 768525926400, 768525926400, 964585635840, 7441920, 282912768],
    [729, 64501920, 5317171568640, 413549021026713600, 737396955836743680, 7441920, 282912768],
    [729, 107542080, 15255112320000, 2056724190535680000, 2884425963438735360, 7441920, 282912768],
    [4096, 310763520, 22490484572160, 105203698943265865728000, 290898300947963880407040, 7441920, 282912768],
    [46656, 5425159680, 607114268098560, 6718894612826573242368000, 1333361537312634301317120, 7441920, 282912768],
    [4096, 673505280, 108616561459200, 2623651399648558448640000, 4008250892978269276078080, 7441920, 282912768],
]

def run():
    for route in (packet_a, packet_b):
        ref = route.derive()
        route.accept(DATA, ref)
        if len(ref) != 36 or sum(x[0] for x in ref) != 115628:
            raise ArithmeticError("packet coverage")
    return "Packet PASS. 36 laws, 115628 assignments, 36 sign reversals."


def negative():
    rejected = 0
    for route in (packet_a, packet_b):
        ref = route.derive()
        route.accept(DATA, ref)
        for i,row in enumerate(DATA):
            for j in range(len(row)):
                changed = [s[:] for s in DATA]
                changed[i][j] += 1
                try:
                    route.accept(changed, ref)
                except ValueError:
                    rejected += 1
                else:
                    raise ArithmeticError("undetected packet corruption")
    if rejected != 504:
        raise ArithmeticError("packet mutation coverage")
    return "Packet controls PASS. 252 entry corruptions, 504 independent rejections."


if __name__ == "__main__":
    print(run())
    print(negative())
