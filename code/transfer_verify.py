"""Exact finite controls for the one-step transfer.

Nine adaptive query experiments on five positions. Each has target weights
1,3,5,7,11, fixed tie order, cutoff 1/20 and a stop before the next
squared-weight sum would exceed 1/8, 1/4 or 1. The first four fields
are expectations of query count, squared-weight sum, indicator of at least
one query and likelihood mass on targets queried once. Next come sum,
indexed sum and maximum of the mixed stopped-hit expectations over
25 pairs. All seven fields use reduced numerator-denominator pairs.
The stopped target-only expectations must be one.

Eight rank-box experiments. Ranks in [0,d) are integers with index order
breaking ties, and l, a, end denote exclusive upper boundaries. Counts
are total, no early edge, no early edge and target rejection/survival to
end, box, total of the sum of the nth powers of coordinate widths, and
the sum of (end-a) to the number of target members not accepted.
For the last statistic ranks beyond end are still included.

The padded Gamma experiment uses eight indexed active sets on five
positions with private padding to size four. Fields are sum, maximum,
strict declines along inclusions, and indexed sum. The following three
rows give f, p times its derivative, mean Gamma and dummy correction.
Each field is again stored as a numerator-denominator pair.

Four final rows count dyadic coverage by the first successful sibling
level for budgets J=1..4 in five-step walks whose increments are
1,4,9 and root interval is (0,64]. A marked step at index J+1 is covered
by an earlier left sibling meeting the count bound J/(2v^2).
"""
import transfer_a
import transfer_b


DATA = [
    [0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    [3, 2, 531697, 2802276, 1, 1, 25, 1, 76, 9, 1079, 9, 2, 3],
    [13, 4, 33242516786270375715488263, 81788507762363126147530800, 1, 1, 0, 1, 205, 18, 4045, 27, 2, 3],
    [0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    [101, 64, 482379606688921, 2485027086202116, 1, 1, 23, 1, 8, 1, 2107, 18, 2, 3],
    [65, 16, 197649082576682580346268255398256183500877946017431, 474498287361545390780113432159086326503107148185600, 1, 1, 0, 1, 2485, 216, 5405, 36, 2, 3],
    [0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    [14, 9, 65885353, 339075396, 1, 1, 23, 1, 6, 1, 347, 4, 1, 2],
    [34, 9, 974865355290689779205010862097, 2351097201696110880921853560000, 1, 1, 0, 1, 63, 8, 1231, 12, 1, 2],
    [1024, 855, 96, 100, 3584, 1024],
    [1024, 855, 29, 29, 7104, 1024],
    [1024, 855, 171, 196, 7680, 1024],
    [1024, 855, 83, 83, 22976, 1024],
    [7776, 5632, 1104, 1176, 88128, 20768],
    [7776, 5632, 428, 428, 301536, 31614],
    [7776, 7175, 2593, 2646, 199584, 38976],
    [7776, 7175, 1429, 1429, 1024920, 80088],
    [784676, 1155, 4030, 693, 0, 1, 356446954, 3465],
    [3512, 15309, 9178, 15309, 61042, 280665, 450976, 841995],
    [173, 252, 215, 112, 41777, 55440, 10949, 6930],
    [144, 125, 14526, 4375, 1576818, 1203125, 3126168, 1203125],
    [99, 1942, 1689, 1494, 394, 700],
    [144, 2099, 1061, 414, 170, 0],
    [90, 955, 306, 91, 16, 0],
    [21, 171, 40, 11, 0, 0]
]


def run():
    for route in (transfer_a, transfer_b):
        route.accept(DATA,route.derive())
    return ("Transfer PASS x2. 9 stopped-query laws, 225 mixed pairs, "
            "35200 rank boxes, 6561 nested padded families, "
            "3 derivative tests, 11907 dyadic overruns.")


def negative():
    n = 0
    for route in (transfer_a, transfer_b):
        ref = route.derive()
        route.accept(DATA,ref)
        for i,row in enumerate(DATA):
            for j in range(len(row)):
                changed = [s[:] for s in DATA]
                changed[i][j] += 1
                try:
                    route.accept(changed,ref)
                except ValueError:
                    n += 1
                else:
                    raise ArithmeticError("missed transfer error")
        # Shift one dyadic count between levels, preserving the row sum.
        for i in range(21,25):
            changed = [s[:] for s in DATA]
            changed[i][1] -= 1
            changed[i][0] += 1
            try:
                route.accept(changed,ref)
            except ValueError:
                n += 1
            else:
                raise ArithmeticError("missed dyadic redistribution")
    if n!=468:
        raise ArithmeticError("transfer controls")
    return "Transfer controls PASS. 234 corruptions, 468 independent rejections."


if __name__=="__main__":
    print(run())
    print(negative())
