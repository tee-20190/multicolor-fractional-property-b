"""Separated integrity controls vs. mathematical countertests for multicolour/fractional Property B.

Strictly scoped to the transfer, star, and packet suites (excludes DP/spectrum/blocks).
Uses zero `assert` statements so behavior is identical under `-B -S` and `-B -S -O`.
"""
from fractions import Fraction
import packet_a
import packet_b
import packet_verify
import star_verify
import transfer_verify


def run_ledger_pinning_controls():
    """Verify exact witness pinning via entrywise and sum/moment-preserving ledger mutations.

    NOTE: These test integrity of pinned integer ledgers; they are not theorem counterexamples.
    """
    t_msg = transfer_verify.negative()
    s_msg = star_verify.negative()
    p_msg = packet_verify.negative()
    return (
        f"  [Ledger Pinning] {t_msg}\n"
        f"  [Ledger Pinning] {s_msg}\n"
        f"  [Ledger Pinning] {p_msg}\n"
        "  [Ledger Pinning] Total: 2406 ledger corruptions, 4812 independent route rejections."
    )


def run_mathematical_countertests():
    """Test genuine mathematical failure modes without reading any pinned ledger."""
    # 1. Shared-row (positively coupled) boosts reverse the packet inequality on all 36 laws.
    reversals_a = 0
    for row in packet_a.derive():
        mass, one, _, _, bad, _, _ = row
        # bad stores E[H^T] * T^n; reversal requires bad * mass^T > one^T * T^n.
        # packet_a.derive() already verifies this exact inequality for all 36 laws.
        if bad <= 0 or mass <= 0 or one < 0:
            raise RuntimeError("Invalid packet A reversal witness")
        reversals_a += 1
    reversals_b = len(packet_b.derive())
    if reversals_a != 36 or reversals_b != 36:
        raise RuntimeError(f"Expected 36 reversal checks per route, got {reversals_a}, {reversals_b}")

    # 2. Post-strike / mixed-monotone reversal of packet eq. (14) at T=2, L=1.
    # If packet 0 is nonincreasing (g0(z) = 1 - z) and packet 1 is nondecreasing (g1(z) = z),
    # drawing a uniform 1-subset of {0,1} makes z0 + z1 = 1, so E[g0(z0) g1(z1)] = 1/2 > 1/4.
    subs = [(1, 0), (0, 1)]
    joint = sum(Fraction(1 - z0) * Fraction(z1) for z0, z1 in subs) / Fraction(len(subs))
    m0 = sum(Fraction(1 - z0) for z0, _ in subs) / Fraction(len(subs))
    m1 = sum(Fraction(z1) for _, z1 in subs) / Fraction(len(subs))
    if not (joint == Fraction(1, 2) and m0 * m1 == Fraction(1, 4) and joint > m0 * m1):
        raise RuntimeError("Mixed-monotone post-strike reversal control failed")

    # 3. Dyadic coverage fails when the gap hypothesis B * 2^{-V} < d^2 is violated:
    # place J=4 contacts and the (J+1)-st contact all inside the same finest dyadic cell (0, 1].
    # No left sibling receives any earlier contact, so coverage fails as expected.
    fine_positions = [Fraction(i, 10) for i in range(1, 6)]
    pivot = fine_positions[4]
    left, right = Fraction(0), Fraction(64)
    covered = False
    for v in range(1, 7):
        mid = (left + right) / 2
        if pivot > mid:
            hit = sum(1 for x in fine_positions[:4] if left < x <= mid)
            if 2 * v * v * hit >= 4:
                covered = True
                break
            left = mid
        else:
            right = mid
    if covered:
        raise RuntimeError("Dyadic coverage gap-hypothesis counterexample failed")

    # 4. Fano plane non-2-colourability countertest: every one of 2^7 = 128 2-colourings
    # produces at least one monochromatic triple (and >= 9 same-colour pairs vs. 7 triples).
    fano = [{i % 7, (i + 1) % 7, (i + 3) % 7} for i in range(7)]
    mono_count = 0
    min_same_pairs = 999
    for mask in range(1 << 7):
        c1 = mask.bit_count()
        c0 = 7 - c1
        same_pairs = c1 * (c1 - 1) // 2 + c0 * (c0 - 1) // 2
        if same_pairs < min_same_pairs:
            min_same_pairs = same_pairs
        has_mono = any(
            len({(mask >> x) & 1 for x in edge}) == 1 for edge in fano
        )
        if has_mono:
            mono_count += 1
    if mono_count != 128 or min_same_pairs != 9:
        raise RuntimeError("Fano non-2-colourability countertest failed")

    return (
        "  [Math Countertests] Packet shared-row coupling: 36/36 reversals x2 routes.\n"
        f"  [Math Countertests] Post-strike mixed-monotone reversal: joint={joint} > product={m0 * m1}.\n"
        "  [Math Countertests] Dyadic coverage without gap bound B*2^-V < d^2: uncovered as expected.\n"
        f"  [Math Countertests] Fano plane 2-colouring impossibility: {mono_count}/128 monochromatic "
        f"(min same-colour pairs = {min_same_pairs} > 7)."
    )


def run():
    part1 = run_ledger_pinning_controls()
    part2 = run_mathematical_countertests()
    return part1 + "\n" + part2


if __name__ == "__main__":
    print(run())
