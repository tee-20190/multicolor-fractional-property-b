# Verification Suite (`code/`) — Multicolour, Fractional & Explicit-Palette Property B

This directory is a self-contained, **pure Python standard-library** verification suite scoped strictly to the unified multicolour / equitable / fractional / explicit-palette Property B manuscript (`../paper.md` / `../src/paper.tex`). No third-party packages are required, and **zero `assert` statements** appear in any module, so execution is identical under both standard and optimized Python modes.

## Quick Clean-Room Replay

```bash
python -B -S verify_multicolour.py
python -B -S -O verify_multicolour.py
```

Both invocations must exit with status code `0` (`RC=0`).

## Explicit Disclosure (Legacy Transfer Cap `1/8`)

In the legacy paired transfer suite (`transfer_a.py`, `transfer_b.py`, `transfer_verify.py`), 3 of the 9 stopped-query laws (rows 0, 3, and 6, corresponding to `cap = 1/8`) terminate immediately before making any query (`E[queries] = 0`), because the initial weight squared exceeds `1/8`. Consequently, **75 of the 225 legacy mixed-pair expectations are identically zero (empty tests)**. We preserve the legacy ledger verbatim for backward reproducibility, disclose this explicitly in `verify_multicolour.py`, and resolve in `property_stress.py` by running **12 strictly active-query dual-route exact `Fraction` laws** (`cap ∈ {1/4, 1/2, 1}` across 4 `(den, l, y)` regimes = **300 mixed pairs, 0 empty laws**, every law making positive expected queries).

## Scope & Honest Separation of Controls

Finite computation verifies exact finite algebraic identities, finite rank-box and query-tree laws, exact small-instance balancing and packet negative dependence, de Caen's Turán constants, and analytic constant chains; it does **not** constitute a machine-checked proof of the asymptotic Theorems 1, 2, 4, or Lemma 3, which rest on the written proof. No Lean proof is distributed in this repository; see `../lean/README.md`.

1. **Dual-Route Exact Transfer, Star & Packet Suites (`transfer_*`, `star_*`, `packet_*`):**
   - Two completely independent exact implementations (`*_a.py` and `*_b.py`) compute every integer / reduced-`Fraction` invariant and cross-check against each other and the pinned ledgers:
     - `transfer`: 9 legacy stopped-query laws (6 active, 3 cap-`1/8` zero-query disclosed above), 35,200 discrete rank boxes, 6,561 nested padded families $\Gamma(\mathcal{A}) \le 2\Gamma(\mathcal{A}')$ + 3 derivative identities, and 11,907 dyadic overruns.
     - `star`: 28 exact $(r, b)$ star-law distributions ($2 \le r \le 8, 1 \le b < r$; 1,764 marked entries) and 26,663 eligible exact-balancing settlement instances (4,046 with risk, 30,492 protected reserve settlements).
     - `packet`: 36 exact $(d, b, n, T, L)$ packet-load laws (115,628 assignments) with exact negative-dependence verification and 36 shared-row sign reversals.
2. **Separated Ledger Witness-Pinning vs. Mathematical Countertests (`negative_controls.py`):**
   - **Ledger Pinning Controls:** 234 transfer + 1,920 star + 252 packet = **2,406 ledger perturbations / 4,812 independent route rejections** (testing ledger pinning, *not* theorem counterexamples).
   - **Mathematical Countertests (ledger-free):**
     - 36/36 reversals of the packet product inequality under shared-row positively coupled boosts across both independent routes.
     - Exact post-strike / mixed-monotone reversal of packet eq. (14) at $T = 2, L = 1$ (`joint = 1/2 > 1/4 = product`).
     - Dyadic coverage failure when the gap hypothesis $B 2^{-V} < d^2$ is violated.
     - Exhaustive Fano plane non-2-colourability across all $2^7 = 128$ binary 2-colourings (128/128 monochromatic; minimum same-colour pairs $= 9 > 7$).
3. **Exact Property & Analytic Stress Suite (`property_stress.py`):**
   - **Active Transfer Suite:** 12 nontrivial active-query laws (300 mixed pairs, 0 empty tests), exact `Fraction` dual-route equality, martingale identity, and stopped-contact bound $\le \rho$.
   - **Exact Marginals & Section 4/9 Constants:** 30 exact `Fraction` star-law checks ($n$ up to $10^{15}$, $r$ up to $100$) confirming exact $p, u, u_+$, eq. (5) ($10^{-50.2} < 10^{-40}$), centre violation ($< 10^{-197}$), and Section 9 displayed charge sum ($\approx 1.19 \times 10^{12} \ll 10^{14} \ll C = 10^{40}$).
   - **de Caen Bound & LP-Duality Shortcut:** Recomputes normalized de Caen constants at $n = 1000$ (`0.764`, `0.340`, `0.085`), verifies the weighted single-block shortcut peak bound, and verifies Theorem 4 boost-tail onset ($n \approx 6.61 \times 10^4$ at $q = 1/2$, $2.6 \times 10^{10}$ at $q = 0.1$).
   - **Packet Falling-Factorial & Union-Event Eq. (14):** 5,446 falling-factorial checks (0 violations) and 60 exact `Fraction` union-event hypergraph instances of eq. (14) (0 violations).
   - **Fano Separation (Remark 10.2):** Explicit verification of the 7 complement independent sets ($\chi_f \le 7/4$), explicit proper $(7:3)$-colouring, and explicit proper $(14:7)$-colouring.

## Integrity Checksums

SHA-256 checksums for all payload files in this directory are recorded in `SHA256SUMS.txt` and checked automatically by `verify_multicolour.py`.
