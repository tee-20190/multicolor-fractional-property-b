# A Uniform Lower Bound for Fractional, Multicolour, Panchromatic, and Equitable Hypergraph Colouring

**Thomas Shanahan** · [ORCID 0009-0002-8914-5603](https://orcid.org/0009-0002-8914-5603) · 28 December 2026

**Research disclosure.** Thomas Shanahan directed this research. AI systems assisted with mathematical arguments, drafting, verification programs and error checking. The manuscript has not been peer reviewed. Computational checks cover selected finite instances and identities.

## Abstract

For integers $1 \le b < r$, assign each vertex of a finite hypergraph a $b$-subset of $[r]$ and require the $b$-subsets on every edge to have empty common intersection. Writing $q = b/r$ and $\sigma = \min(q, 1-q)$, we prove that for all sufficiently large $n$ and uniformly over $2 \le r \le n^{1/10}$ and $1 \le b < r$, every $n$-uniform hypergraph with at most
$$
  c_{r,b}\, n^{1-1/r} (r/b)^n, \qquad c_{r,b} = 10^{-150}\frac{\sigma}{r^2 q},
$$
edges admits a proper $(r:b)$-colouring—in fact, simultaneously avoiding colour-specific edge families $\mathcal{H}_1, \dots, \mathcal{H}_r$ of this size—with no assumption on vertex degrees, edge intersections, or the number of vertices. For $2 \le r \le (\log n)^{1/6}$, the colour-class sizes can simultaneously be prescribed to any values $d_i \in \{\lfloor vq \rfloor, \lceil vq \rceil\}$ summing to $bv$ (in particular, equitable class sizes). The endpoints $b = 1$ and $b = r - 1$ recover ordinary $r$-colouring and panchromatic $r$-colouring, removing the logarithmic losses in Cherkashin–Kozik (for every fixed $r \ge 3$), Akhmejanova–Shabanov (equitable), and Akhmejanova–Balogh–Shabanov (panchromatic), while for intermediate $2 \le b \le r - 2$ the polynomial exponent $1 - 1/r$ strictly improves the square-root bound of Akhmejanova–Longbrake.

The proof uses a change of distribution across $r - 1$ independent groups of binary choices—each mediating between a leaf colour and a common centre colour—coupled with a weighted binary transfer inequality that simultaneously bounds the rejection risk on arbitrary centre targets while preventing all leaf violations. We obtain the transfer inequality by adapting the restarted adaptive-query argument of OpenAI Codex and Cinna Davis. For equal set sizes, an unrefereed note of Wade Davis and OpenAI Codex already uses arbitrary target weights and a minimax step to get one law for all targets. An unrefereed note of OpenAI Codex and Cinna Davis already treats two families with unequal set sizes, under mass bounds on both. Our inequality allows unequal set sizes on both sides and puts no bound on the number of targets. Reserved vertices then permit exact class-size balancing.

In a self-contained second part (Section 10), we treat the complementary regime where the palette denominator is allowed to grow with $n$ at fixed rational $q = b/d$. While a lower bound of order $n q^{-n}$ (for fixed $q$) on the unweighted independent-set threshold already follows from de Caen's 1983 Turán bound (with better constants) and the fractional chromatic bound $\chi_f(H) \le 1/q$ at order $c_q n q^{-n}$ follows from a weighted form of de Caen's bound or a short single-block random-set plus linear-programming duality argument, our packet construction proves the existence of a proper $(dT:bT)$-colouring with explicit, **vertex-independent** multiplicity $T = n\lceil 10 d \log n\rceil = O_q(n\log n)$, avoiding both $|V(H)|$-dependent multiplicities and any duality black box.

---

## 1. Main results

All hypergraphs are finite, and all logarithms are natural unless marked otherwise. Write $m(n; r, b)$ for the minimum number of edges of an $n$-uniform hypergraph admitting no proper $(r:b)$-colouring, where each vertex receives a $b$-subset of $[r] = \{1, \dots, r\}$ and no edge is contained in a single colour class. A *colour class* is the set of vertices whose assigned $b$-subset contains that colour. Put
$$
  q = \frac{b}{r}, \qquad \sigma = \min(q, 1 - q), \qquad c_{r,b} = 10^{-150}\frac{\sigma}{r^2 q}.
$$

**Theorem 1 (Fixed-palette $(r:b)$-colouring).** *There is an absolute constant $n_0$ such that for all $n \ge n_0$, all integers $2 \le r \le n^{1/10}$, and all $1 \le b < r$,*
$$
  m(n; r, b) > c_{r,b}\, n^{1-1/r} q^{-n}. \tag{1}
$$
*In fact, if each colour $i \in [r]$ is given its own family $\mathcal{H}_i$ of at most $c_{r,b}\, n^{1-1/r} q^{-n}$ subsets of size $n$ on a common finite vertex set, there is an assignment of $b$-subsets of $[r]$ to vertices such that no $F \in \mathcal{H}_i$ lies entirely in colour class $i$, simultaneously for all $i \in [r]$.*

**Theorem 2 (Exact prescribed and equitable class sizes).** *For all sufficiently large $n$, all $2 \le r \le (\log n)^{1/6}$, and all $1 \le b < r$, under the same edge bounds as in Theorem 1 on a $v$-vertex ground set, we may in addition prescribe the colour-class sizes to any integers $d_1, \dots, d_r \in \{\lfloor vq \rfloor, \lceil vq \rceil\}$ satisfying $\sum_{i=1}^r d_i = bv$. In particular, one can always attain equitable colour-class sizes differing by at most one.*

The conclusions of Theorems 1 and 2 extend immediately to hypergraphs of minimum edge size at least $n$ by retaining any $n$ vertices of each edge. Neither theorem assumes any upper bound on the number of vertices $v$, vertex degrees, or pairwise edge intersections. The numerical constants are deliberately loose; both theorems hold for all sufficiently large $n$ uniformly over the stated parameter ranges, with no claimed small-$n$ onset. For $r = 1$ or $b = r$, every nonempty edge is monochromatic, while $b = 0$ is vacuous.

### Consequences of Theorems 1 and 2

* **Ordinary $r$-colouring ($b = 1$).** Theorem 1 yields $m(n, r) = m(n; r, 1) > 10^{-150} r^{-2} n^{1-1/r} r^n$ uniformly for $2 \le r \le n^{1/10}$. At $r = 2$, this matches the $\Omega(2^n \sqrt{n})$ order announced by OpenAI Codex and Cinna Davis [CD] (and independently proved in Lean by Antham [An]); we do not improve the binary exponent. At every fixed $r \ge 3$, it removes the $(\log n)^{-(1-1/r)}$ factor from the bound of Cherkashin and Kozik [CK] (formalized in Lean by Monteiro [Mo]).
* **Panchromatic $r$-colouring ($b = r - 1$).** Assigning to each vertex the unique colour absent from its $(r-1)$-subset turns a proper $(r:r-1)$-colouring into a *panchromatic* $r$-colouring (every edge meets all $r$ colour classes). For fixed $r$, Theorem 1 yields $\Omega_r(n^{1-1/r}(r/(r-1))^n)$, removing the logarithmic loss in Akhmejanova, Balogh, and Shabanov [ABS]. By Theorem 2, the panchromatic colour classes can simultaneously be chosen equitable for $r \le (\log n)^{1/6}$.
* **Intermediate fractional ratios ($2 \le b \le r - 2$).** For fixed $r, b$, the polynomial prefactor $n^{1-1/r}$ strictly improves the $\sqrt{n/\log n}$ prefactor of Akhmejanova and Longbrake [AL]. Even when $r/b$ is an integer, substituting an ordinary $(r/b)$-colouring by disjoint blocks of $b$ colours would yield only the exponent $1 - b/r$ from the ordinary bound, whereas Theorem 1 achieves $1 - 1/r$.
* **Equitable $r$-colouring ($b = 1$, Theorem 2).** For fixed $r$ (and uniformly up to $r \le (\log n)^{1/6}$), Theorem 2 removes the logarithmic loss in Akhmejanova and Shabanov [AS], whose bound scales as $(n/\log n)^{1-1/r}$ over the slightly wider growing range $r < (\log n)^{1/5}$.
* **Growing palette from Theorem 1 vs. explicit $O_q(n\log n)$ palette in Theorem 4.** Fixing rational $q \in (0, 1)$ and choosing $r$ a multiple of its denominator within $O_q(1)$ of $\log n$ with $b = qr$, Theorem 1 already gives a proper $(r:b)$-colouring at $\Omega_q(n q^{-n} / (\log n)^2)$ edges with palette size $O_q(\log n)$. In Section 10, an independent elementary packet construction (**Theorem 4**) removes the $(\log n)^{-2}$ loss and reaches $c_q n q^{-n}$ edges with a proper $(dT:bT)$-colouring of explicit, vertex-independent multiplicity $T = n\lceil 10 d \log n \rceil = O_q(n\log n)$. As detailed in Section 10, the fractional bound $\chi_f(H) \le 1/q$ at order $c_q n q^{-n}$ already follows from a weighted form of de Caen's 1983 Turán bound [dC] (or via a short single-block random-set plus LP-duality argument); the new content of Theorem 4 is the explicit vertex-independent multiplicity $T = O_q(n\log n)$ without duality.

### Relation to recent binary notes

The transfer lemma behind Theorems 1 and 2 has close binary predecessors. It adapts the argument of [CD]. For equal set sizes, [WDC] already has arbitrary target weights, a finite minimax step, and one set of vertex orders that serves every target. For two families with unequal set sizes, [CD2] already has a version under mass bounds on both families. All three notes are unrefereed, and none states an edge bound for colouring hypergraphs with more than two colours. The second remark after Lemma 3 gives the exact comparison. What we add is a simultaneous bound for all targets when the set sizes are unequal, the reduction of $r$ colours to $r - 1$ binary groups, the uniform range of $r$, and exact balancing.

### Organization

Section 2 states the weighted binary transfer lemma (Lemma 3). Sections 3–5 deduce Theorems 1 and 2 from Lemma 3. Sections 6–9 prove Lemma 3 via rank boxes, restarted adaptive queries, capped incidence charges, tilt removal, and finite convex separation. Section 10 presents Theorem 4 (the independent explicit-palette packet construction), its comparison with de Caen's bound and LP duality, and the Fano separation between $\chi_f \le 2$ and ordinary 2-colourability. Section 11 collects full literature comparisons, priority boundaries, and references.

---

## 2. A weighted binary transfer lemma

Use a separate size parameter $N$. Put
$$
  L = \log N, \qquad \ell = \frac{1 - 2L/N}{2}, \qquad \delta = 10^{-12}, \qquad C = 10^{40}.
$$
Call an integer *regular* if it lies in $[N - N^{2/3}, N]$. Let $\mathcal{E}$ be a finite indexed family of regular-size sets on a common finite ground set satisfying
$$
  \Lambda = \sum_{E \in \mathcal{E}} 2^{-|E|} \le \delta N.
$$
Draw independent uniform ranks $T_x \in [0, 1]$ on the ground set. Process positions with rank at most $1/2$ in increasing order of rank, accepting each position unless accepting it would complete an entirely accepted member of $\mathcal{E}$. Reject all other positions, including all positions with rank above $1/2$. Call a rejection occurring at rank at most $1/2$ a *change*. Each change can be charged to a distinct set $E \in \mathcal{E}$ lying entirely below $1/2$, namely one witness member of $\mathcal{E}$ that would have been completed by that position.

**Lemma 3 (Weighted binary transfer).** *For all sufficiently large $N$, there exists a probability law on the rank vector $(T_x)$, with density at most $2$ relative to the product uniform law on $[0, 1]^V$, having all three of the following properties:*

1. *Almost surely, there is no change at or below rank $\ell$.*
2. *Simultaneously for every regular-size target set $F \subseteq V$,*
   $$
     \Pr(F \text{ is entirely rejected}) \le C\, 2^{-|F|}. \tag{2}
   $$
3. *For every target set $F$ of arbitrary size $t$, $\Pr(F \text{ is entirely rejected}) \le 2(1 - \ell)^t$, and for every set $F$ of size $t$, $\Pr(F \text{ is entirely accepted}) \le 2^{1-t}$.*

In particular, no member of $\mathcal{E}$ is ever entirely accepted under this law. Crucially, the **same** law works simultaneously for all regular target sets $F$, regardless of their number or incidence structure relative to $\mathcal{E}$. Property 3 follows immediately from the density bound $2$ and Property 1. Section 9 obtains the simultaneous bound (2) from weighted one-shot tests by finite-dimensional convex separation; no algorithm for computing the separating mixture is required.

*Remark on the constant $C$.* The constant $C = 10^{40}$ is deliberately loose. As verified in Section 9, the displayed charges contributing to the weighted estimate (7) sum to roughly $1.2 \times 10^{12}$ (with Section 6 discards of order $2.2 \times 10^4$), so a constant on the order of $10^{14}$ already suffices.

*Remark on earlier binary bounds of this type.* Two unrefereed notes, dated 26 and 27 December 2026, already contain parts of Lemma 3.

The first is [WDC]. Let $\mathcal{A}$ be a family of $m$ distinct $n$-sets, and run the greedy rule over all vertices in a uniformly random order. For all sufficiently large $n$, the note claims one set of orders, of probability at least $0.95$, such that every $n$-set $F$ is entirely rejected with conditional probability at most $C_0 m/(n 4^n)$, where $C_0 = 2 \cdot 10^{25}$. For $m \le \delta n 2^n$ this is at most $C_0 \delta\, 2^{-n}$. So when all sets have one common size, it already gives a simultaneous bound of the form (2) for any number of targets, and it holds for every $m$. Its proof puts an arbitrary probability measure on the targets into the queries. It then removes the dependence on that measure by finite minimax, which plays the role of the convex separation in Section 9. The note calls itself a research candidate awaiting independent review.

The second is [CD2]. Its signed lemma takes two families with set sizes in $[s, s + \Delta]$, where $\Delta \le s/\log s$. This range of sizes is wider than ours. If the sum of $2^{-|E|}$ over each family is at most $10^{-30}\sqrt{s}$, a greedy rule of the same kind violates no set of either family with probability at least $0.9$. The queries use size-dependent weights. An extra set of any size $f$ is violated with probability at most $(1/2 + (\log s)/(4s))^f$; compare Property 3. The lemma does not state a bound $C\, 2^{-|F|}$ for each target without a bound on the total target mass.

Lemma 3 adds the simultaneous bound (2) for active sets and targets of unequal regular sizes, which the multicolour reduction needs. The proof handles unequal sizes by private dummy padding and uses a one-sided window ending at $1/2$.

---

## 3. Assigning pairs of alternatives

Return to the parameters $n, r, b$ of Theorem 1. Write $D = \log n$ and set
$$
  h = \frac{q}{n}\left(\frac{D}{r} + 200\right), \quad p = q + h, \quad u = q - (r - 1)h, \quad
  \theta = \frac{\sigma}{4r}, \quad z = h\left(1 + \frac{1}{10r}\right), \quad
  M = c_{r,b}\, n^{1-1/r} q^{-n}.
$$
The elementary inequality $1 + x \le e^x$ (valid for all real $x$, including negative $x$) gives the basic estimates
$$
  M p^n \le c_{r,b} e^{200} n, \qquad M u^n \le c_{r,b} e^{-200(r-1)}. \tag{3}
$$
Call colours $1, \dots, r - 1$ *leaves* and colour $r$ the *centre*. At each vertex independently, draw one of the following types:

* For each leaf $i \in [r-1]$, draw *flexible type $i$* with probability $\theta$. Choose a uniform $(b-1)$-subset from $[r] \setminus \{i, r\}$, and leave a binary choice to adjoin either $i$ or $r$. That binary choice will be made by acceptance (adjoin $i$) or rejection (adjoin $r$) in group $i$.
* For each leaf $i \in [r-1]$, draw *reserve type $i$* with probability $z$. Choose a uniform $(b-1)$-subset from $[r] \setminus \{i, r\}$ and adjoin $i$. Only the balancing step in Section 5 may later swap a reserve vertex from $i$ to $r$.
* Of the remaining probability, allocate absolute mass $u - (r - 1)\theta/2$ to a uniform $b$-subset of $[r]$ containing $r$, and the leftover mass $1 - u - (r - 1)(\theta/2 + z)$ to a uniform $b$-subset of $[r]$ avoiding $r$.

All of these weights are strictly positive probabilities for sufficiently large $n$: indeed $rh = o(\sigma)$ uniformly because $q/\sigma \le r$ and $r \le n^{1/10}$, while $(r - 1)\theta < \sigma/4$ and $(r - 1)z = o(\sigma)$, leaving $u - (r - 1)\theta/2 > 0$ and $1 - u - (r - 1)(\theta/2 + z) > 0$. The boundary cases $b = 1$ (empty common $(b-1)$-set) and $b = r - 1$ (full common $(b-1)$-set) require no change to these rules.

Define the **reference law** by resolving all flexible binary choices via independent fair coins. Under the reference law, a vertex contains the centre $r$ with probability $u$, so by symmetry across leaves it contains each leaf $i < r$ with probability $(b - u)/(r - 1) = p$. We also track the *enlarged centre class*, formed by including all reserve vertices together with all vertices carrying $r$; its reference probability is
$$
  u_+ = u + (r - 1)z = q + \frac{r - 1}{10 r} h.
$$

First expose all vertex types and fixed subsets, leaving only the flexible binary choices unexposed. For an edge $F$ and a tested colour, *discard* the test if some vertex of $F$ already excludes that colour (or, for the enlarged centre class, excludes both $r$ and all reserve types). Otherwise call the test *live*. Write $A_i$ for the set of vertices of flexible type $i$. A live test for leaf $i$ succeeds if and only if every vertex in $F \cap A_i$ is accepted; flexible choices in other groups $j \ne i$ have no effect on leaf $i$ because leaf $i$'s membership in their common $(b-1)$-sets is already fixed. A live centre test—and likewise a live enlarged centre test, using the same family $\mathcal{H}_r$—succeeds if and only if every vertex in $F \cap A_i$ is rejected for every $i < r$.

Assign each live test *reference mass* $2^{-s}$, where $s$ is its total number of required flexible choices, and assign each discarded test mass $0$. Each mass equals the conditional success probability of the test under the reference law; hence an individual test of type leaf, centre, or enlarged centre has expected reference mass $p^n$, $u^n$, or $u_+^n$, respectively.

For a leaf test, consider its single required group size $|F \cap A_i|$; for a centre or enlarged centre test, consider the $r - 1$ required group sizes $|F \cap A_i|$ ($i < r$) separately. Weighted by the test's reference mass and normalized by its expectation $v_0^n$ (where $v_0 \in \{p, u, u_+\}$), each individual group size has distribution
$$
  \mathrm{Bin}\!\left(n, \frac{\theta}{2 v_0}\right), \qquad v_0 = p,\ u,\ \text{or } u_+. \tag{4}
$$
Indeed, this is simply conditioning on a successful test under the reference law, where at each vertex independently the joint probability of having flexible type $i$ and choosing the required direction is $\theta/2$. No independence between different group sizes of the same centre test is asserted or used.

---

## 4. Regular restrictions and proof of Theorem 1

Set
$$
  N_* = \frac{n\theta}{2q} = \frac{n\sigma}{8rq}, \qquad N = \big\lceil N_* + N_*^{2/3}/3 \big\rceil.
$$
Since $q/\sigma \le r$ and $\sigma/q \le 1$, we have
$$
  \frac{n}{8r^2} \le N_* \le \frac{n}{8r}.
$$
The three binomial means $n\theta/(2 v_0)$ in (4) differ from $N_*$ by at most $O(N_*(D + r)/n) = o(N_*^{2/3})$ uniformly for $r \le n^{1/10}$. Hence for sufficiently large $n$, the distance from each mean to either endpoint of the regular interval $[N - N^{2/3}, N]$ of Section 2 is at least $N_*^{2/3}/4$. Elementary binomial Chernoff bounds therefore give a tail of at most $2\exp(-c_0 N^{1/3})$ for an absolute constant $c_0 > 0$: specifically, for a binomial random variable of mean $\nu$ and $0 < t < \nu$, bounding its exponential moment by $\exp(\nu(e^s - 1))$ at $s = \log(1 \pm t/\nu)$ yields two-sided deviation probability at most $2\exp(-t^2/(3\nu))$.

Call a live test *exceptional* if at least one of its required group sizes $|F \cap A_i|$ fails to be regular (including size $0$). By (4) and a union bound over at most $r - 1$ groups, the expected reference mass of an individual test restricted to being exceptional is at most $2r\exp(-c_0 N^{1/3}) v_0^n$. Across all leaves, the centre, and the enlarged centre combined, the unrestricted expected reference mass is at most $(r + 1) M p^n = O(n)$ by (3) and $u_+ \le p$. Consequently, the expected total exceptional reference mass is at most $\exp(-c_1 N^{1/3})$ for an absolute constant $c_1 > 0$.

For each leaf $i < r$, let $\mathcal{E}_i$ be the indexed family of required sets $F \cap A_i$ coming from live nonexceptional tests $F \in \mathcal{H}_i$, and write $\Lambda_i = \sum_{E \in \mathcal{E}_i} 2^{-|E|}$ for their total reference mass. By Markov's inequality, (3), and $N \ge N_* = n\sigma/(8rq)$, the probability that **any** $\Lambda_i$ exceeds $\delta N$ is at most
$$
  \frac{r M p^n}{\delta N} \le \frac{8 \cdot 10^{-150} e^{200}}{\delta} < 10^{-40}. \tag{5}
$$
Let $G_0$ be the event that $\Lambda_i \le \delta N$ for all $i < r$. We work with unconditioned expectations carrying the indicator $\mathbf{1}_{G_0}$. On $G_0$, independently for each group $i < r$, replace the fair coins on $A_i$ by the acceptance/rejection outcomes produced by Lemma 3 applied to $\mathcal{E}_i$; off $G_0$, use ordinary independent ranks and declare failure. Because there are only finitely many initial outcomes, no measurable selection issue arises.

On $G_0$, no nonexceptional leaf test succeeds. Because the rank laws across groups $i < r$ are independent conditional on the initial outcome, every nonexceptional live centre test $F \in \mathcal{H}_r$ succeeds with conditional probability at most $C^{r-1} \prod_{i=1}^{r-1} 2^{-|F \cap A_i|}$, i.e., at most $C^{r-1}$ times its reference mass. This is precisely why we require the simultaneous estimate (2) over all regular targets. For any exceptional test (leaf, centre, or enlarged centre), Property 3 of Lemma 3 multiplies its reference mass by at most
$$
  2^r (1 + 2L/N)^n \le \exp\!\big(O(r + r^2 \log n)\big),
$$
since summing the required group sizes over $i < r$ gives at most $n$ and $2(1 - \ell) = 1 + 2L/N$. Because $N \ge n/(8r^2)$ and $r \le n^{1/10}$, we have $r^2 \log n \le n^{1/5} \log n = o(N^{1/3})$ uniformly across the range of Theorem 1. Hence all exceptional tests together contribute $o(1)$ in expectation—with no union bound over the unweighted count of live tests.

Combining the failure probability of $G_0$, the nonexceptional centre tests, and the exceptional tests, the probability of any violation on $G_0$ is at most
$$
  C^{r-1} M u^n + o(1) \le c_{r,b} (C e^{-200})^{r-1} + o(1) < \frac{1}{100}
$$
for all sufficiently large $n$ (as $C = 10^{40} < e^{93} \ll e^{200}$). Since $\Pr(G_0^c) < 10^{-40}$, a valid $(r:b)$-colouring exists with probability at least $0.98$, proving Theorem 1.

The exact same computation shows that the number $Q$ of successful enlarged centre tests satisfies
$$
  \mathbb{E}[\mathbf{1}_{G_0} Q] \le C^{r-1} M u_+^n + o(1). \tag{6}
$$
We do not require these enlarged tests to fail; we use (6) in Section 5 to protect against creating centre violations during reserve swaps.

---

## 5. Exact balancing (Proof of Theorem 2)

Assume $2 \le r \le D^{1/6}$ (recall $D = \log n$) and let $d_1, \dots, d_r \in \{\lfloor vq \rfloor, \lceil vq \rceil\}$ satisfy $\sum_{i=1}^r d_i = bv$. Set
$$
  v_0 = \frac{1 - q}{q} \frac{n^2}{12 D}.
$$

### Small vertex sets ($v \le v_0$)

Construct any deterministic $v \times b$ array of rows, each consisting of $b$ distinct colours from $[r]$, in which colour $i$ appears in exactly $d_i$ rows. Explicitly, list the colours with $d_i = \lceil vq \rceil$ first followed by the rest, repeat this cyclic order of length $r$ periodically, and partition its first $bv$ entries into $v$ consecutive blocks of length $b$. Since $b < r$, every block contains $b$ distinct colours and each colour $i$ occurs exactly $d_i$ times.

Now permute the $v$ rows uniformly at random. If $v < n$, no edge test can exist and the deterministic array already suffices. For $v \ge n$ and a colour $i$ with $d_i < n$, no edge test in $\mathcal{H}_i$ can succeed. Otherwise $n \le d_i \le qv + 1$, whence $v - n + 1 \ge (1 - q)v$. For any single $n$-set $F \in \mathcal{H}_i$, the probability that $F$ lies inside colour class $i$ is at most
$$
  \prod_{j=0}^{n-1} \frac{d_i - j}{v - j}
  \le q^n \exp\!\left(\frac{n}{q(v - n + 1)} - \frac{(1 - q) n(n - 1)}{2 q v}\right)
  \le q^n e^{-4D}
$$
for large $n$. Indeed, writing $(d_i - j)/(v - j) \le q + 1/(v - j) - (1-q)j/(v - j)$ and using $1 + x \le e^x$ gives the middle inequality; the ratio of the first exponent term to the magnitude of the second is at most $2/((1 - q)^2(n - 1)) = o(1)$, while $(1 - q)n(n - 1)/(2qv) \ge (1 - q)n(n - 1)/(2 q v_0) = 6D(1 - 1/n)$. A union bound over at most $rM \le n q^{-n}$ tests across all $r$ colours gives failure probability at most $n e^{-4D} = o(1)$.

### Large vertex sets ($v > v_0$)

Apply the construction of Sections 3–4, and put
$$
  H = h v, \qquad t = \frac{H}{100 r}.
$$
Since $v > v_0$ and $h \ge q D/(rn)$, we have $H \ge (1 - q)n/(12 r) \ge n/(12 r^2)$ and $t \ge n/(1200 r^3)$. For each leaf $i < r$, the number of reserve vertices of type $i$ is $\mathrm{Bin}(v, z)$ with mean $zv = H + 10 t$. Also define the *tentative count* of leaf $i$ by treating all flexible vertices of $A_i$ with rank at most $1/2$ as accepted, **before** any changes. Under the reference rank law, this tentative count is $\mathrm{Bin}(v, p)$ with mean $pv = vq + H$. On $G_0$, its deviation probability (measured with the indicator $\mathbf{1}_{G_0}$) is at most twice the unconditional reference probability, because only group $i$'s ranks enter that count and the density bound $2$ of Lemma 3 holds conditional on every initial outcome in $G_0$.

Apart from $G_0^c$, with probability $1 - o(1)$ simultaneously for every leaf $i < r$, both the reserve count and the tentative count lie within $t$ of their reference means. For the reserves, this follows from the binomial Chernoff bound because $t^2/(zv) \ge H/(20000\, r^2) \ge n/(240000\, r^4) \gg \log(2r)$. For the tentative count, $p(1 - p) \le 2q(1 - q)$ eventually; apply the same bound to the rarer of membership or nonmembership (whose mean is at most $4 v q(1 - q)$ and strictly exceeds $t$), using
$$
  \frac{t^2}{v q(1 - q)} \ge \frac{D}{120000\, r^4} \gg \log(2r),
$$
where the ratio to $\log(2r)$ tends to infinity uniformly by our choice of $v_0$ and $r \le D^{1/6}$. Notice that these estimates hold uniformly regardless of how large $v$ may be.

We also require at most $H/4$ changes in total across all leaf groups. By the distinct-witness charging in Section 2 and the density factor $2$ of Lemma 3, the expected total number of changes on $G_0$ (counting zero off $G_0$) is at most $2 r M p^n$. By Markov's inequality and (3), the probability of exceeding $H/4$ changes is at most
$$
  \frac{8 r M p^n}{H} \le 96 \cdot 10^{-150} e^{200} \frac{\sigma}{q(1 - q)} < \frac{1}{100}.
$$
Finally, by (6) and $u_+ = q + (r - 1)h/(10r)$,
$$
  \mathbb{E}[\mathbf{1}_{G_0} Q] \le C^{r-1} c_{r,b}\, n^{1 - 9/(10r)} e^{20} + o(1) = o(t),
$$
since $D/r$ dominates $r + \log(2r)$ uniformly for $r \le D^{1/6}$ (so $C^{r-1} n^{-9/(10r)} \ll n^{-1/(2r)} \ll r^{-3}$). Hence with positive probability we simultaneously achieve $G_0$, no colour-class violations, all reserve and tentative counts within $t$ of their means, at most $H/4$ total changes, and $Q \le t$.

Fix such an outcome. Since each leaf $i$'s final count equals its tentative count minus its changes (at most $H/4$) and $d_i \in [vq - 1, vq + 1]$, leaf $i$'s actual excess over $d_i$ lies in
$$
  [H - t - H/4 - 1,\; H + t + 1] \subseteq (0,\; H + 2t].
$$
Each of the at most $t$ successful enlarged centre tests contains at least one reserve vertex, because no actual centre violation occurred. Withhold one reserve vertex from each successful enlarged centre test (at most $t$ vertices withheld in total across all leaves). Every leaf $i < r$ still retains at least $(H + 10t) - t - t = H + 8t$ available reserve vertices. Change precisely leaf $i$'s excess many of its available reserves from $i$ to $r$, leaving their common $(b-1)$-subsets untouched. Each leaf class only shrinks (so no leaf violation can be created), every potential new centre violation was already a successful enlarged centre test and still retains its withheld vertex outside the centre, and every leaf class now has exact size $d_i$; the centre class therefore automatically has exact size $bv - \sum_{i < r} d_i = d_r$. This completes the proof of Theorem 2. $\square$

---

## 6. Proof of Lemma 3 — weighted tests and rank boxes

Return to the notation of Section 2. Sections 6–9 adapt the quantile, restart, likelihood, capped second-moment, and integration argument of OpenAI Codex and Cinna Davis [CD] to two separate families, active sets and targets. For equal set sizes, arbitrary target weights in the queries and the passage to one law for all targets already appear in [WDC]. Two families with unequal set sizes already appear in [CD2], under mass bounds on both. Here the regular lengths may be unequal on both sides, the window is one-sided and ends at $1/2$, and there is no bound on the number of targets.

Let $(\pi_F)$ be any probability distribution on a nonempty finite collection of regular-size target sets $F$. Write $t = |F|$, $s_E = |E|$, and $B_F$ for the event that $F$ is entirely rejected. We construct a good event $G$ with probability at least $9/10$ under the original product uniform rank law, such that on $G$ no change occurs through rank $\ell$, and
$$
  \sum_F \pi_F 2^{|F|} \Pr(G \cap B_F) \le 10^{38}. \tag{7}
$$
The weights $\pi_F$ are used inside the adaptive queries of Section 7 as well as in the final charge (7). (If the ground set admits no regular target sets, conditioning the product law on no active set below $\ell$ already satisfies Lemma 3.)

Put $p_* = 1 - \ell$. First require in $G$ that no $E \in \mathcal{E}$ lies entirely below $\ell$. This fails with probability at most $\Lambda (2\ell)^{N - N^{2/3}} = o(1)$ and guarantees no change at or below $\ell$. Throughout, ignore ties and equalities of ranks to fixed thresholds, which have probability zero.

Fix a regular target $F$. A *link* at $x \in F$ is a set $E \setminus \{x\}$ for some $E \in \mathcal{E}$ satisfying $E \cap F = \{x\}$. Let $b_x$ be the earliest completion time of a link at $x$ clamped to $[\ell, 1/2]$, taking $b_x = 1/2$ if no link at $x$ completes before $1/2$. Notice that $(b_x)_{x \in F}$ depends only on the ranks outside $F$. When $B_F$ holds and no early change occurs, any change at $x \in F$ must be witnessed by a set $E$ whose other elements were already accepted earlier—hence outside $F$, forming a link at $x$ completed before $T_x$. Thus on the first requirement of $G$, $B_F$ implies the rank box $T_x \ge b_x$ for all $x \in F$, whose conditional probability given the outside ranks is
$$
  P = \prod_{x \in F} (1 - b_x).
$$
For $\ell \le y < 1/2$, call $x \in F$ *active at $y$* if some link at $x$ lies entirely below $y$. The expected count of active pairs $(x, E)$ at $y$ is at most $\sum_E y^{s_E - 1}$. Define $R = t^{-1}\sum_{x \in F} (1 - b_x)^t$. Writing $(1 - b_x)^t = 2^{-t} + \int_{b_x}^{1/2} t(1 - y)^{t-1}\,dy$ and integrating gives
$$
  \mathbb{E}[R] \le 2^{-t} + \int_\ell^{1/2} (1 - y)^{t-1} \sum_{E \in \mathcal{E}} y^{s_E - 1}\,dy \le 2^{-t}(1 + 16\delta L).
$$
Indeed, uniformly for $y \in [\ell, 1/2]$ and regular $s, t \in [N - N^{2/3}, N]$,
$$
  (2(1 - y))^t (2y)^s \le 2, \tag{8}
$$
because with $z = 1 - 2y \in [0, 2L/N]$ we have $\log((1 + z)^t(1 - z)^s) \le (t - s)z \le 2 L N^{-1/3} \le \log 2$ eventually; we then use $1/(y(1 - y)) \le 8$ and interval length $1/2 - \ell = L/N$.

In bounding (7), discard all outcomes with $P < R/L$; this contributes at most $(1 + 16\delta L)/L = 1/L + 16\delta$ to (7). (A discard bounds part of the sum (7) directly and is not a condition imposed on $G$.) Order the thresholds $b_1 \le \dots \le b_t$, set $u_i = t \log(1 - b_i)$, and put $k_0 = \lceil t/(4\log L) \rceil$. We claim that some index $k \ge k_0$ satisfies
$$
  u_k \ge \log P + 4\log(t/k) - 6.
$$
Otherwise, on the first $k_0$ indices Jensen's inequality and $R \le LP$ give $\sum_{i=1}^{k_0} (u_i - \log P) \le k_0 \log(t R / (k_0 P)) \le k_0 \log(t L / k_0) = (1/4 + o(1))t$, while on the remaining indices $\sum_{i > k_0} (u_i - \log P) \le 4\sum_{i=1}^t \log(t/i) - 6(t - k_0) \le 4t - 6(t - k_0)$, making the total sum strictly negative—contradicting $\sum_{i=1}^t (u_i - \log P) = 0$.

Choose the smallest such $k \ge k_0$. Introduce a grid of mesh $1/N$ with a single uniform random shift in $[0, 1/N)$ independent of all ranks, and let $y$ be the smallest grid point satisfying $y \ge b_k$. Note that grid rounding can push $y$ to $1/2$ or beyond (into $[1/2, 1/2 + 1/N)$); every such choice is immediately discarded by the $y \ge h_a$ cut below, since $h_a \le 1/2$. Let $a = 2^{-j}$ ($j \ge 0$) be the unique dyadic scale with $at/2 < k \le at$. Both $y$ and $a$ depend solely on the outside ranks and the grid shift. Since $y - b_k < 1/N$ and $1/(1 - y) \le 3$ on $[\ell, 1/2]$, rounding costs at most a factor $e^3$ in $(1 - y)^t$, so
$$
  P \le e^9 (k/t)^4 (1 - y)^t. \tag{9}
$$
For each dyadic scale $a \ge 1/(4\log L)$, define $h_a = a^{2/N}/2$ (note $\ell \le h_a \le 1/2$ eventually). Discard all choices with $y \ge h_a$. By (8) evaluated at $h_a$ with $s = N$, the inequality (9) contributes at most $2 e^9 a^2$ per scale to (7). Finally, require in $G$ that at every scale $a$, at most $aN/1024$ sets of $\mathcal{E}$ lie entirely below $h_a$. The expected count of such sets is $\sum_E h_a^{s_E} \le 2\Lambda a^2$ (since $a^{-2N^{-1/3}} \le 2$ eventually), so Markov's inequality and summing $a = 2^{-j}$ incur a total probability cost of at most $4096\delta$.

On every surviving box (with $\ell \le y < h_a \le 1/2$), we have $k > aN/3$, at least $k$ active positions of $F$ at the cut $y$, and at most $aN/1024$ sets of $\mathcal{E}$ disjoint from $F$ and entirely below $y$. Both of the latter conditions are measurable from the ranks outside $F$ and the selected cut $y$.

---

## 7. Restarting the queries

Run a separate adaptive query tree for each dyadic scale $a = 2^{-j}$ used in Section 6. The exploration never inspects the grid shift and reveals only the binary bits $\mathbf{1}_{\{T_x > \ell\}}$, never querying a position twice along any root-to-leaf path. After $j_F$ queries in $F$, put
$$
  Y_F = p_*^{-j_F} \mathbf{1}_{\{\text{all queried members of } F \text{ satisfy } T_x > \ell\}}.
$$
The weight of a family is $\sum \pi_F Y_F$. Each root starts with all positive-weight targets, empty query history, depth $i = 0$, and integer parameter $q = 1 + j$ (this local integer parameter $q$ in Sections 7–9 is unrelated to the rational ratio $b/r$ of Section 1).

A node starts with a family $\mathcal{H}$ of positive entry weight $w$, a fixed query history, a depth $i$, and a parameter $q$. Set
$$
  T = \lfloor L/32 \rfloor, \qquad B = 10^5 q, \qquad
  J = \left\lfloor \frac{aN}{128 \cdot 2^i} \right\rfloor, \qquad
  d = \frac{10^{15} q 2^i}{aN}.
$$
If $q > T$, the node is a *leaf*. Otherwise expand it as follows (since $i \le q \le T$, uniformly $J \ge aN/(256 \cdot 2^i)$ and $J/L^3 \to \infty$). Set
$$
  S = 1 + \frac{1}{w}\sum_{F \in \mathcal{H}} \pi_F Y_F, \qquad
  W_x = \frac{1}{w S} \sum_{F \in \mathcal{H} : x \in F} \pi_F Y_F
$$
using the current multipliers $Y_F$. Starting from $S = 2$, while there exists an unqueried position with $W_x > d$, query one such position according to a fixed deterministic tie-breaking rule. Note that the query choices depend on the fixed target weights $\pi$; the dependence on $\pi$ is removed only at the final convex separation step in Section 9. When the round terminates, count the surviving rank boxes of all targets $F \in \mathcal{H}$ having at most $J$ members queried during this round. The box tests are purely analytical and never guide any query.

### Dyadic blocks and coverage

At each step of the round, write $W$ for the chosen position's weight $W_x$, and let $Q$ accumulate $\sum W^2$ across the round; its updated value is predictable before seeing the query answer. For each level $v = 1, \dots, V = \lceil 4 \log_2 N \rceil$, partition $(0, B]$ into $2^v$ half-open intervals of width $\epsilon = B 2^{-v}$, open on the left. A *block* consists of the steps whose updated $Q$ falls in one interval. For each nonempty block, spawn a child at the block's endpoint with depth $i + 1$, parameter $q + v$, and the history truncated to that endpoint, passing along only those $F \in \mathcal{H}$ of positive current weight having at most $J$ members queried so far in this round and at least $J/(2v^2)$ members queried inside this block. Omit empty children. Endpoints are stopping times because the next queried position and updated $Q$ are predictable, and a specified path never depends on answers from any sibling or continuation of its parent beyond the endpoint.

Require for $G$ that $Q \le B$ in every expanded round. This guarantees coverage on $G$: follow any target $F$ whose box holds at its chosen scale $a$. Whenever a round queries more than $J$ members of $F$, track the nested dyadic intervals containing its $(J + 1)$-st query. At level $0$, none of the first $J$ queries precedes the interval $(0, B]$; at level $V$, all $J$ precede the interval because $B 2^{-V} < d^2$. Each increment in the count of preceding queries occurs inside a left sibling block at some level $v \in \{1, \dots, V\}$. Since $\sum_{v \ge 1} 1/(2v^2) < 1$, some left sibling block receives at least $J/(2v^2)$ of those $J$ queries and passes $F$ to its child (its weight stays positive because the box forces all ranks in $F$ above $\ell$). Repeating until $F$ is counted or enters a leaf ensures that at counting or leaf entry, $F$ has at most $\sum_{i \ge 0} aN/(128 \cdot 2^i) = aN/64$ queried members.

Our final requirement for $G$ is that every child at level $v$ has entry weight at most $w e^{-400(q + v)}$. We bound both failure events conditional only on entry to the parent node with its fixed history.

### Two tail estimates

At a single query step, let $X = \mathbf{1}_{\{T_x > \ell\}}/p_* - 1$. Then $X$ has conditional mean $0$, $1/2 \le |X| \le 1$ for large $N$, and $S$ is multiplied by $1 + WX$. Writing $H = \sum (WX - \log(1 + WX))$ across the round, $\sqrt{S} e^{H/16}$ is a nonnegative supermartingale: its step multiplier $(1 + z)^{7/16} e^{z/16}$ at $z = WX$ is concave on $(-1, 1]$ (its second derivative has the sign of $(8 + z)^2 - 112 < 0$). Moreover $z - \log(1 + z) \ge z^2/5$ on $(-1, 1]$ by integrating $z/(1 + z)$, giving $Q \le 20 H$. Since $S \ge 1$ and initially $S = 2$, Markov's inequality bounds the probability that $Q > B$ by $\sqrt{2} e^{-B/320}$.

For a specified block at level $v$, omit its first step and let $Z$ be the sum of $WX$ over the remaining steps of the block (zero if empty). By the interval width, the sum of $W^2$ over these steps is at most $\epsilon$, and inclusion is predictable. Because a centered random variable of range length at most $2W$ has log moment generating function at $\eta$ bounded by $\eta^2 W^2$ (integrating twice a tilted variance of at most $W^2$), multiplying conditional exponential bounds with squared-weight compensation and optimizing $\eta$ gives
$$
  \Pr\big(Z > 100\sqrt{\epsilon(q + v)}\big) \le e^{-2500(q + v)}.
$$
For any target $F \in \mathcal{H}$ of positive starting multiplier, tilt the measure by the ratio of its endpoint multiplier to its starting multiplier (stopping as soon as the block is absent). This defines a mean-one likelihood because there are finitely many queries and every fresh queried member of $F$ is forced above $\ell$, while fresh queries outside $F$ retain their ordinary conditional law. Thus the same lower-tail bound applies to the part of $Z$ coming from steps outside $F$. Passing $F$ to the child requires at least $J/(4v^2)$ queried members of $F$ after omitting the block's first step (as $J \ge 4V^2$), whose drift contribution under the tilt is at least
$$
  \frac{J d}{8 v^2} \ge \frac{10^{15} q}{2048 v^2} \ge 200\sqrt{\epsilon(q + v)},
$$
using $v^2 \sqrt{1 + v}\, 2^{-v/2} \le 2000$ (direct check for $v \le 16$ and decreasing ratios thereafter). Consequently, passage of $F$ together with $Z \le 100\sqrt{\epsilon(q + v)}$ has tilted probability at most $e^{-2500(q + v)}$. Multiplying by starting weights, summing over $F \in \mathcal{H}$, and applying Markov's inequality together with the upper tail of $Z$ bounds the child-weight failure probability by $2 e^{-2100(q + v)}$.

For a given root and sum $s$ of positive level increments, there are at most $4^s$ path labels (compositions of $s$ times the $2^v$ interval choices at each step), and hence at most $4^q$ labels of parameter $q$ across all roots. Summing both failure probabilities over all labels (charging each child test at its new parameter $q + v$) costs less than $1/1000$. Together with Section 6, $\Pr(G) \ge 9/10$ eventually.

From this point on we use only local properties of $G$; no fresh rank is conditioned on global success. Every reached node on $G$ satisfies $w \le e^{-400 s}$. At leaves, $q > T$ implies $s \ge q/2$ eventually since the root parameter $1 + j = o(T)$. Every surviving box requires all target ranks above $\ell$, so conditional on entry to a leaf, the sum of weighted normalized probabilities of that event is at most $(2p_*)^N w \le N^2 w$. Leaves therefore contribute at most $N^2 \sum_{q > T} 4^q e^{-200 q} = o(1)$ to (7).

---

## 8. Charging the terminal boxes

Fix an expanded path label and a grid cut $\ell \le y < h_a$. (As noted in Section 6, any rounded grid point $y \ge 1/2$ is already discarded because $h_a \le 1/2$, so every retained cut satisfies $\ell \le y < 1/2$.) For a counted target $F$, condition on the terminal query history, the grid shift, and the ranks outside $F$. Whether scale $a$ and cut $y$ are selected for $F$ is completely determined by this information, and the conditional box probability is exactly $P Y_F$: queried ranks are independent uniforms on the intervals specified by their answers (a negative answer excludes the box; a positive answer multiplies the box probability by $1/p_*$), while unqueried ranks remain independent uniforms. By (9), the normalized box probability is at most
$$
  e^9 (k/t)^4 (2(1 - y))^N Y_F.
$$
Retain the two outside-measurable conditions from the end of Section 6. Since at most $aN/64$ members of $F$ are queried along the path and $k > aN/3$, at least $k/2$ active positions of $F$ at cut $y$ are unqueried.

Now redraw the ranks on $F$ from their conditional law given the query history, **without** enforcing the box, keeping outside ranks fixed. Call a position *early* if its rank is below $y$, and a set *early* if all its positions are early. Because $y \ge 2/5$, the independent early indicators on the at least $k/2$ unqueried active positions have mean sum at least $k/5$ and variance at most their mean; by Chebyshev's inequality and $k \to \infty$, with probability at least $1/2$ at least $k/8$ unqueried active positions are early. Each yields a distinct early set in $\mathcal{E}$ intersecting $F$ in a distinct singleton. Paying a factor of $2$, we include this redraw event; integrating over the redraw restores the ordinary terminal law, so by linearity the resulting bounds sum inside one common probability space.

Let $D_F$ count early sets $E \in \mathcal{E}$ containing at least one queried member of $F$. For a fixed path label, grid shift, and pair $(E, F)$, we claim
$$
  \mathbb{E}\big[\mathbf{1}_{\{\text{reached}\}} Y_F \mathbf{1}_{\{E \text{ early with a queried member of } F\}}\big]
  \le y^{s_E} \rho, \qquad \rho = \frac{y - \ell}{y p_*} = O(L/N).
$$
Indeed, follow the specified path (stopping if absent), additionally tracking whether queried positions are early without using that extra information in decisions. Put $X_E = y^{-j_E} \mathbf{1}_{\{\text{all queried members of } E \text{ are early}\}}$, where $j_E$ is the number of queried positions in $E$. At termination, the conditional probability that $E$ is early is $y^{s_E} X_E$. Before any position in $E \cap F$ is queried, $X_E Y_F$ is a martingale because at most one factor changes at each step; at the first query in $E \cap F$, the conditional mean multiplier is $\rho$, and at every subsequent query in $E \cap F$ it is at most $1$. Stopping immediately before a prospective first common query (or at termination) yields expected pre-query mass at most $1$ by nonnegativity, proving the claim.

Consequently, redraws with $D_F > aN/1024$ contribute at most
$$
  2 e^9 (2(1 - y))^N \frac{1024 \rho}{aN} \sum_{E \in \mathcal{E}} y^{s_E} \le 4096 e^9 \delta \rho / a
$$
by (8) and $\sum_F \pi_F = 1$. Summing over $O(L)$ grid cuts, $O(4^T) = O(N^{1/20})$ expanded path labels, and $1/a \le 4\log L$ gives a combined contribution of $o(1)$.

### A capped incidence sum

Pad every $E \in \mathcal{E}$ to exact size $N$ by adjoining $N - s_E \le N^{2/3}$ private dummy positions that are permanently early. Let $U$ be the number of early sets in $\mathcal{E}$ and $m_x$ the number of early sets containing position $x$ (including dummy positions). On every remaining redraw we have
$$
  U \ge \frac{k}{8}, \qquad U - m_x \ge \frac{k}{16} \quad (x \in F), \qquad
  \sum_{\substack{x \in F \\ x \text{ unqueried}}} m_x \ge \frac{U}{2}.
$$
The first two inequalities follow from the at least $k/8$ singleton contacts (any fixed $x$ can lie in at most one of those $k/8$ early sets, losing at most one contact). The third follows because at most $aN/1024 + aN/1024 = aN/512 < 3k/512$ early sets miss every unqueried member of $F$ (by the disjoint-set cap and the $D_F$ cap).

Define
$$
  \gamma_x = \frac{N m_x (U - m_x)}{(N + U)(N + U - m_x)}, \qquad \Gamma = \sum_x \gamma_x.
$$
Then on every remaining redraw,
$$
  \sum_{\substack{x \in F \\ x \text{ unqueried}}} \gamma_x
  \ge \frac{N U}{2(N + U)} \frac{k}{16 N + k} \ge \frac{k^2}{306 N}.
$$
At termination of the round, the total incident weight $\sum_{F \in \mathcal{H} : x \in F} \pi_F Y_F$ on any unqueried position $x$ is at most $w S d$. Using $(k/t)^4 \le 4 a^2 (k/N)^2$, substituting the lower bound for $k^2$, and interchanging the sums over $F$ and unqueried $x$ bounds the contribution of this expanded label and grid cut by
$$
  2448 e^9 (2(1 - y))^N \frac{a^2 d}{N}\,
  \mathbb{E}\big[\mathbf{1}_{\{\text{reached},\, w \le e^{-400 s}\}}\, w S \Gamma\big], \tag{10}
$$
where $w$ is evaluated at node entry and $S$ at termination of the round. Every dropped restriction was on nonnegative terms.

---

## 9. Removing the tilt, summing over cuts, and convex separation

First, for any two nested families $\mathcal{A} \subseteq \mathcal{A}'$ of padded early $N$-sets, we have $\Gamma(\mathcal{A}) \le 2\Gamma(\mathcal{A}')$. Indeed, put $g_x = N(U - m_x)/(N + U - m_x)$ and $f_{\mathcal{A}}(C) = \sum_{x \in C} g_x$ for any $N$-set $C$. In $(N + U)\Gamma(\mathcal{A}) = \sum_x m_x g_x$, the sum over $x \in C$ is at most $U f_{\mathcal{A}}(C)$, while the sum over $x \notin C$ is at most
$$
  \frac{NU}{N + U} \sum_{x \notin C} m_x = \frac{NU}{N + U} \sum_{x \in C} (U - m_x) \le U f_{\mathcal{A}}(C),
$$
where the equality uses the fact that every set in $\mathcal{A}$ has exact padded size $N$. Since $g_x$ is weakly increasing in the family $\mathcal{A}$, averaging over $C \in \mathcal{A}'$ and using monotonicity of $U/(N + U)$ gives $\Gamma(\mathcal{A}) \le 2\Gamma(\mathcal{A}')$ because $\sum_{C \in \mathcal{A}'} f_{\mathcal{A}'}(C) = (N + |\mathcal{A}'|)\Gamma(\mathcal{A}')$. (The case $\mathcal{A} = \emptyset$ is immediate.)

Conditional on entry to the node, $S - 1$ at termination is a convex combination of ratios of terminal to entry multipliers $Y_F$ over targets $F \in \mathcal{H}$ of positive entry weight. For each such ratio, the tilted law on the fresh ranks can be coupled to an independent uniform sample by replacing any fresh rank $t$ queried inside $F$ with $\ell + p_* t \ge t$, directing the process using the resulting bits and leaving unqueried ranks unchanged. Multiplying the conditional density ratios along any fixed path confirms this exact law. Although the explored path may change under this coupling, every realized rank only increases, so the early family $\mathcal{A}$ only shrinks. By the nested-family bound $\Gamma(\mathcal{A}) \le 2\Gamma(\mathcal{A}')$, the conditional expectation of $S\Gamma = \Gamma + (S - 1)\Gamma$ is at most $3$ times the ordinary conditional expectation of $\Gamma$. Since the indicator and $w$ in (10) are determined at node entry, the tower property bounds the expectation factor in (10) by $3 e^{-400 s} \mathbb{E}[\Gamma]$.

For ordinary independent uniform ranks, define $\Phi(z) = z^2/(N + z)$ and $f(y) = \mathbb{E}[\Phi(U)]$. Differentiating this finite product expectation with respect to each actual position in turn and multiplying by its presence probability $y$ gives
$$
  y f'(y) = \mathbb{E}\sum_{x\text{ actual}} \big(\Phi(U) - \Phi(U - m_x)\big).
$$
Each summand algebraically equals $\gamma_x + (m_x/U)\Phi(U)$ (with $0/0 = 0$). Summed over all positions including dummies, this yields $\Gamma + N\Phi(U)$. The omitted dummy summands are nonnegative and total at most $N^{2/3} U$ since $0 \le \Phi' \le 1$ and each set has at most $N^{2/3}$ dummies. Integrating against $(2y)^{-N}/y$ gives
$$
  \int_\ell^{1/2} (2y)^{-N} \mathbb{E}[\Gamma]\,\frac{dy}{y}
  \le \big[(2y)^{-N} f(y)\big]_\ell^{1/2}
      + N^{2/3} \int_\ell^{1/2} (2y)^{-N} \sum_{E \in \mathcal{E}} y^{s_E}\,\frac{dy}{y}
  \le 2\Lambda,
$$
using $f(1/2) \le \mathbb{E}[U(1/2)] \le \Lambda$, $\log(1/(2\ell)) = O(L/N)$, and $(2\ell)^{-N^{2/3}} = 1 + o(1)$.

Now average the grid sum in (10) over its independent uniform shift in $[0, 1/N)$. Because $4 y(1 - y) \le 1$, the cut-dependent integral contributes at most
$$
  N \int_\ell^{1/2} (2(1 - y))^N \mathbb{E}[\Gamma]\,dy \le 2 N \Lambda.
$$
Multiplying by the prefactor $3 \cdot 2448 e^9$ and summing $a^2 d e^{-400 s}$ over all expanded labels (recalling $i \le s$ and at most $4^s$ labels per root) gives a total from (10) of at most $6 \cdot 2448 e^9 \Lambda \sum a^2 d e^{-400 s}$, where
$$
  \sum a^2 d e^{-400 s} \le \frac{10^{15}}{N} \sum_{j, s \ge 0} 2^{-j} (1 + j + s) 8^s e^{-400 s} \le \frac{10^{16}}{N}.
$$
With $\Lambda \le \delta N = 10^{-12} N$, the total contribution of (10) is roughly $1.2 \times 10^{12}$ (and the Section 6 discards add $\approx 2.2 \times 10^4$, while leaves and large $D_F$ add $o(1)$). This proves (7) with massive room to spare (indeed $\approx 10^{14}$ would suffice in place of $C = 10^{40}$).

### Passing to a single $\pi$-independent law by convex separation

Adjoin the independent grid shift to the underlying probability space, condition on $G$ (which has probability at least $9/10$), and project back onto the rank vector $(T_x)$. This yields a probability law on ranks with density at most $10/9 \le 2$ relative to the product uniform law, zero probability of a change at or below $\ell$, and weighted normalized rejection probability at most $(10/9) \cdot 10^{38} < C = 10^{40}$. Because the adaptive restart queries in Sections 7–8 depend on the target weights $\pi$, this conditional law **depends on $\pi$**. We now remove the $\pi$-dependence to obtain a single law working simultaneously for all regular targets.

Partition the rank hypercube $[0, 1]^V$ into finitely many open cells recording the complete total ordering of the coordinates together with each coordinate's comparison against $\ell$ and $1/2$. Up to null sets, every target rejection event $B_F$ and the no-change-through-$\ell$ condition are finite unions of these cells. Let $\mathcal{K}$ be the set of probability vectors on these finitely many cells that are supported on the no-early-change cells and assign each cell mass at most twice its product uniform measure. Then $\mathcal{K}$ is nonempty, compact, and convex; realizing any vector in $\mathcal{K}$ by constant density on each cell produces a rank law of density at most $2$ with no change at or below $\ell$.

Consider the linear map sending each vector in $\mathcal{K}$ to the vector of normalized rejection probabilities $\big(2^{|F|} \Pr(B_F)\big)_F$ indexed by all regular target sets $F \subseteq V$. Its image $\mathcal{M}$ is compact and convex. Suppose for contradiction that $\mathcal{M}$ is disjoint from the closed orthant $(-\infty, C]^m$ (where $m$ is the number of regular targets). By the strict hyperplane separation theorem in $\mathbb{R}^m$, there exists a nonzero normal vector $\pi \in \mathbb{R}^m$ such that $\inf_{u \in \mathcal{M}} \langle \pi, u \rangle > \sup_{v \in (-\infty, C]^m} \langle \pi, v \rangle$. Because $(-\infty, C]^m$ extends to $-\infty$ in every coordinate, every coordinate of $\pi$ must be nonnegative; normalizing so that $\sum_F \pi_F = 1$ gives a probability distribution $\pi$ with $\sum_F \pi_F 2^{|F|} \Pr_\mu(B_F) > C$ for every $\mu \in \mathcal{K}$. Yet projecting the $\pi$-dependent conditioned law above onto the cell partition yields an element of $\mathcal{K}$ whose $\pi$-weighted normalized rejection sum is at most $(10/9) \cdot 10^{38} < C$, a contradiction. Therefore $\mathcal{M}$ meets $(-\infty, C]^m$, yielding a **single** $\pi$-independent law satisfying (2) simultaneously for all regular targets. This proves Lemma 3 and completes the proofs of Theorems 1 and 2. $\square$

---

## 10. Explicit vertex-independent palettes for fractional colouring at order $n q^{-n}$

In Theorem 1, fixing a rational ratio $q = b/d$ and taking $r \approx \log n$ gives a proper $(r:b)$-colouring at $\Omega_q(n q^{-n}/(\log n)^2)$ edges. We now give an independent elementary construction that removes the $(\log n)^{-2}$ loss and reaches $c_q n q^{-n}$ edges with an explicit, vertex-independent palette multiplicity $T = O_q(n \log n)$.

### 10.1 Statement, de Caen's bound, LP duality, and Fano separation

Fix a rational number $q = b/d$ with integers $1 \le b < d$. Recall that the *fractional chromatic number* $\chi_f(H)$ is the infimum of $r/s$ over all proper $(r:s)$-colourings of $H$.

**Theorem 4 (Explicit vertex-independent $O_q(n\log n)$ palette).** *Fix integers $1 \le b < d$, write $q = b/d$, and put*
$$
  \eta = \frac{1 - q}{512}, \qquad A = 2 e^{1/q}, \qquad c_q = \frac{\eta}{100 d^2 A}, \qquad
  L = \lceil 10 d \log n \rceil, \qquad T = n L.
$$
*For all sufficiently large $n$ depending only on $b, d$, every finite hypergraph $H$ of minimum edge size at least $n$ with at most*
$$
  c_q\, n q^{-n} \tag{11}
$$
*edges admits a proper $(dT : bT)$-colouring. In particular, $\chi_f(H) \le 1/q$, and at $q = 1/2$ this yields a proper $(2T : T)$-colouring with $T = O(n \log n)$ for up to $c_{1/2}\, n 2^n$ edges.*

**Remark 10.1 (Classical de Caen Turán bound, LP duality, and exact novelty of Theorem 4).**
1. *Unweighted independent-set threshold (de Caen 1983).* An $n$-uniform hypergraph on $v$ vertices with fewer than $T(v, k, n)$ edges cannot hit every $k$-subset of its vertices, where $T(v, k, n)$ is the Turán number. By de Caen's classical bound [dC],
   $$
     T(v, k, n) \ge \frac{v - k + 1}{v - n + 1}\,\frac{\binom{v}{n}}{\binom{k - 1}{n - 1}}.
   $$
   Setting $k = \lceil qv \rceil$ and minimizing over $v = \Theta_q(n^2)$ already establishes that any $n$-uniform hypergraph with fewer than $\Theta_q(n q^{-n})$ edges contains an independent set of size at least $qv$, with far better leading constants than $c_q$ in (11):

   | $q$ | $\min_v T_{\mathrm{dC}} / (n q^{-n})$ at $n = 50$ | $n = 200$ | $n = 1000$ | Minimizing $v / n^2$ at $n = 1000$ |
   | --- | --- | --- | --- | --- |
   | $0.25$ | $0.746$ | $0.760$ | $0.764$ | $1.54$ |
   | $0.50$ | $0.346$ | $0.342$ | $0.340$ | $0.51$ |
   | $0.75$ | $0.091$ | $0.087$ | $0.085$ | $0.17$ |

   In particular, at $q = 1/2$, de Caen's theorem already implies that fewer than $\approx 0.340\, n 2^n$ edges guarantee an independent set of at least half the vertices.

2. *Fractional chromatic bound $\chi_f(H) \le 1/q$ via weighted independent sets and LP duality.* By standard linear-programming duality, $\chi_f(H) \le 1/q$ holds if and only if for every nonnegative vertex weight function $w : V(H) \to \mathbb{R}_{\ge 0}$ there exists an independent set $I \subseteq V(H)$ with $w(I) \ge q\, w(V)$. That weighted statement at order $c_q' n q^{-n}$ follows from a weighted form of de Caen's bound, or directly in five short steps using a single block partition without packets:
   (i) order vertices by decreasing weight $w$, pad with weight-$0$ vertices, and split into blocks of sizes $d, d, 2d, 4d, \dots$;
   (ii) pick a uniform $qs$-subset in each block of size $s$ and independently add every vertex with probability $1/n$ to form a set $S$ with $\mathbb{E}[w(S)] = (q + (1 - q)/n)W$ ($W = w(V)$);
   (iii) delete the last vertex (at position $t \ge n$, of weight $\le W/t$) from every edge $E \subseteq S$;
   (iv) sampling without replacement gives $\Pr(E \subseteq S) \le A' q^n \exp(-\eta' n^2/t)$ (plus a negligible $> n/8$ boost tail);
   (v) since $\max_{t \ge n} e^{-\eta' n^2/t}/t = 1/(e \eta' n^2)$, the expected deleted weight is at most $|E(H)| (A' + 1) q^n W / (e \eta' n^2) \le (1 - q)W/n$ once $|E(H)| \le c_q' n q^{-n}$.

3. *Genuine new content of Theorem 4.* LP duality alone produces a rational colouring whose denominator (multiplicity) can grow arbitrarily with $|V(H)|$. **The new contribution of Theorem 4 is the existence of a proper $(dT : bT)$-colouring with explicit, vertex-independent multiplicity $T = O_q(n \log n)$**—independent of $|V(H)|$, degrees, and edge intersections, and obtained in a single probabilistic experiment without invoking LP duality.

4. *Substantial asymptotic onset.* As in Theorems 1–2, "sufficiently large $n$" in Theorem 4 is substantial: even the boost-tail step $2^n n^{-n/8} \le q^n e^{-\eta n}$ in Section 10.3 requires $n \gtrsim 6.6 \times 10^4$ at $q = 1/2$, $n \gtrsim 1.7 \times 10^7$ at $q = 1/4$, and $n \gtrsim 2.6 \times 10^{10}$ at $q = 0.1$.

**Remark 10.2 (Separation between $\chi_f \le 2$ and ordinary 2-colourability).** Having a proper $(2T : T)$-colouring at $q = 1/2$ does not imply ordinary $2$-colourability (Property B). For a concrete separation at ratio $2$, take the Fano $3$-uniform hypergraph on $\mathbb{Z}/7\mathbb{Z}$ with the seven cyclic triples $\{i, i+1, i+3\}$. Every two triples intersect (the six nonzero differences mod $7$ appear once each), so the seven complements of the triples are independent $4$-sets covering each vertex $4$ times. This already gives $\chi_f \le 7/4 < 2$, and by thinning gives a $(7:3)$-colouring and (by duplicating the fourfold cover and thinning each vertex from $8$ to $7$ colours) an explicit proper $(14:7)$-colouring. Yet there is no ordinary $2$-colouring: every unordered pair lies in a unique triple, so a proper $2$-colouring would need exactly $7$ monochromatic pairs (one per triple), whereas even the most balanced $4+3$ split of $7$ vertices produces $\binom{4}{2} + \binom{3}{2} = 9$ monochromatic pairs.

### 10.2 The packet experiment

Shrink each edge of $H$ to $n$ vertices (dropping duplicates) and temporarily remove isolated vertices. Write $M$ for the number of remaining edges (assumed positive; $M = 0$ is trivial) and $D_v$ for the degree of vertex $v$. Order the vertices by nonincreasing degree, breaking ties arbitrarily, and partition this order into consecutive blocks of sizes $d, 2d, 4d, \dots$, padding only the last block with isolated dummy vertices.

Partition the palette $[dT]$ into $T$ disjoint *packets* of $d$ colours each.
* **Base cyclic assignment (sampling without replacement on vertices):** Independently for each packet and each block of size $s$, uniformly permute a multiset containing each residue modulo $d$ exactly $s/d$ times. Give a vertex assigned residue $i$ the cyclic interval of $b$ colours $\{i, i+1, \dots, i+b-1\} \pmod d$ inside this packet. In any fixed *column* (one colour of the packet), the vertices receiving it within a block of size $s$ form a uniform $qs$-subset. No independence across columns is assumed.
* **Boost surplus (sampling without replacement on packets):** Independently of the block permutations, each vertex independently chooses a uniform $L$-subset of the $T$ packets and receives **all** $d$ colours in those boosted packets. Every vertex now holds exactly $bT + (d - b)L$ colours. Within any single packet, the boost indicators are independent across vertices with marginal probability $L/T = 1/n$.
* **Preselected strikes:** For every edge $E$ and every column of every packet, independently and uniformly preselect one vertex among the last $\lceil n/2 \rceil$ vertices of $E$ in the degree order. If every vertex of $E$ holds that column after boosts, *strike* that column from the preselected vertex. Crucially, all violation tests evaluate membership **before** any strikes occur. A strike never creates a new violation. When a vertex suffers any strike in a packet, it loses at most $d$ colours in that packet, and we conservatively charge the full $d$ colours whenever the packet contains at least one strike at $v$.

### 10.3 The degree-prefix estimate

Fix a vertex $v$ and put $x = n D_v / M \in (0, n]$. Suppose $v$ is eligible to be preselected on an edge $E$. For any particular column, we claim
$$
  \Pr(E \text{ has this column in common after boosts}) \le A q^n e^{-\eta x}. \tag{12}
$$
For any $a \le qs$ prescribed unboosted vertices in one block of size $s$, the falling-factorial probability that all $a$ receive the column satisfies
$$
  \frac{(qs)_a}{(s)_a} = q^a \prod_{j=0}^{a-1} \left(1 - \frac{(1 - q)j}{q(s - j)}\right)
  \le q^a \exp\!\left(-\frac{1 - q}{2q} \frac{a(a - 1)}{s}\right),
$$
and the probability is $0$ for $a > qs$. Without the exponential correction, averaging over the independent boost choices of the $n$ vertices of $E$ gives at most $q^n (1 + (1/q - 1)/n)^n \le q^n e^{1/q}$, which already proves (12) whenever $x < 1$.

Now suppose $x \ge 1$. Because $v$ lies among the last $\lceil n/2 \rceil$ vertices of $E$, at least $\lfloor n/2 \rfloor$ members of $E$ lie in the prefix ending at $v$ (including $v$). By the degree sum $\sum_u D_u = nM$, the prefix has length at most $nM / D_v = n^2/x$. The blocks of sizes $d, 2d, 4d, \dots$ touched by this prefix have total size at most $2n^2/x + d \le 3n^2/x$ for large $n$, and there are $O(\log n)$ touched blocks. On the event that at most $n/8$ members of $E$ are boosted in this packet, let $a_i$ count the unboosted members of $E$ from the prefix in touched block $i$ (of size $s_i$). Then $\sum_i (a_i - 1)_+ \ge \lfloor n/2 \rfloor - n/8 - O(\log n) \ge n/4$ for large $n$. By Cauchy–Schwarz (since $a_i(a_i - 1) \ge (a_i - 1)_+^2$),
$$
  \sum_i \frac{a_i(a_i - 1)}{s_i} \ge \frac{\big(\sum_i (a_i - 1)_+\big)^2}{\sum_i s_i} \ge \frac{(n/4)^2}{3n^2/x} = \frac{x}{48}.
$$
Since $(1 - q)/(96 q) \ge (1 - q)/512 = \eta$, multiplying the block bounds over all unboosted vertices of $E$ (retaining the negative exponential only on the prefix) and averaging over boost patterns with at most $n/8$ boosts contributes at most $q^n e^{1/q} e^{-\eta x}$. Finally, the probability of more than $n/8$ boosts in $E$ is at most $2^n n^{-n/8} \le q^n e^{-\eta n}$ for large $n$, completing the proof of (12).

### 10.4 Negative dependence across packets and completion of Theorem 4

Fix a vertex $v$ and let $B_j$ be the event that some edge-column pair in packet $j$ triggers a strike at $v$. By (12), a union bound over the $d$ columns and at most $D_v$ edges containing $v$, and independence of the preselections (each hitting $v$ with probability $1/\lceil n/2 \rceil \le 2/n$),
$$
  p_v = \Pr(B_j) \le \frac{2 d D_v}{n} A q^n e^{-\eta x} \le \frac{2 d A c_q}{n}\, x e^{-\eta x}. \tag{13}
$$
Since $\max_{x > 0} x e^{-\eta x} = (e\eta)^{-1} < 1/\eta$ and $\sum_v x = n^2$, this gives
$$
  p_v \le \frac{1}{50 d n}, \qquad \sum_v p_v \le 2 d A c_q n.
$$

We next establish negative-orthant dependence across any set $J \subseteq [T]$ of packets:
$$
  \Pr\!\left(\bigcap_{j \in J} B_j\right) \le p_v^{|J|}. \tag{14}
$$
*Proof of (14).* Condition on the entire vertex-by-packet boost indicator matrix $Z = (z_{u,j})$. Conditional on $Z$, the base permutations and preselections are mutually independent across packets, so
$$
  \Pr\!\left(\bigcap_{j \in J} B_j \,\Big|\, Z\right) = \prod_{j \in J} g_j(Z_{\cdot, j}),
$$
where each $g_j(Z_{\cdot, j}) = \Pr(B_j \mid Z_{\cdot, j}) \in [0, 1]$ is **coordinatewise nondecreasing** in the boost indicators of packet $j$ (because violation tests occur before any strikes, with fixed preselection laws; adding a boost can only enlarge the set of covered edges). Fix all rows of $Z$ except the row $z_{u,\cdot}$ of one vertex $u$. As a function of $z_{u,j} \in \{0, 1\}$, each factor is affine: $g_j = \alpha_j + \beta_j z_{u,j}$ with $\alpha_j, \beta_j \ge 0$. Expanding $\prod_{j \in J} (\alpha_j + \beta_j z_{u,j})$ yields a sum of nonnegative coefficients multiplying monomials $\prod_{j \in S} z_{u,j}$ ($S \subseteq J$). For a uniform $L$-subset of $[T]$, each such monomial has expectation
$$
  \mathbb{E}\!\left[\prod_{j \in S} z_{u,j}\right] = \frac{(L)_{|S|}}{(T)_{|S|}} \le \left(\frac{L}{T}\right)^{|S|}.
$$
Therefore replacing row $u$ by independent $\mathrm{Bernoulli}(L/T)$ bits can only increase the expectation while preserving every single-packet marginal. Repeating this replacement sequentially for every vertex $u$ makes the packet factors completely independent with unchanged marginals $p_v$, proving (14).

*(Note: Testing membership before strikes is essential for (14). If strike decisions instead interacted sequentially across steps so that some factor became nonincreasing in a boost bit, the product inequality can reverse—for instance, at $T = 2, L = 1$, pairing $g_0(z) = 1 - z$ with $g_1(z) = z$ gives joint expectation $1/2 > 1/4 = \mathbb{E}[g_0]\mathbb{E}[g_1]$.)*

Finally, set $h = \lceil L/d \rceil$. By (14) and a union bound over all $\binom{T}{h}$ sets of $h$ packets and all vertices $v$, the probability that some vertex suffers strikes in at least $h$ packets is at most
$$
  \binom{T}{h} \sum_v p_v^h
  \le \frac{eT}{h} \left(\frac{eT}{50 d n h}\right)^{h-1} (2 d A c_q n)
  \le 2 e d^2 A c_q n^2 \left(\frac{e}{50}\right)^{h-1} = o(1),
$$
using $T/h \le nd$ in the middle step and $h \ge 10\log n$ in the last. Hence there exists an outcome in which every vertex suffers strikes in at most $h - 1$ packets, losing at most $d(h - 1) < L \le (d - b)L$ colours. Every remaining vertex still holds at least $bT$ colours; thinning each vertex's palette arbitrarily to exact size $bT$ and restoring isolated vertices with arbitrary $bT$-subsets produces a proper $(dT : bT)$-colouring. This proves Theorem 4. $\square$

### 10.5 Upper-bound and Turán context

For scale, an upper construction of order $O_q(n^2 q^{-n})$ for the threshold forcing $\chi_f(H) > 1/q$ follows from the standard random-edge argument: on $v = n^2$ vertices, draw independent uniform $n$-sets with replacement. Any fixed subset of $\lceil qv \rceil$ vertices contains a given random $n$-set with probability at least $q^n (1 - 1/(qn))^n \ge c_q' q^n$ for a constant $c_q' > 0$ and large $n$. With $\lceil 2v q^{-n}/c_q' \rceil = O_q(n^2 q^{-n})$ draws, the probability of missing some $\lceil qv \rceil$-set is at most $2^v e^{-2v} < 1$; deduplicating leaves a hypergraph with $\alpha(H) < qv$, hence $\chi_f(H) \ge v/\alpha(H) > 1/q$. The factor of $n$ between this random upper bound and the $\Omega_q(n q^{-n})$ lower bound (11) / de Caen's theorem remains open here.

In the related extremal literature, Goyal [Go] constructs explicit half-set covers with polynomial overhead (weaker than the random $O_q(n^2 q^{-n})$ upper bound, but constructive), while Woo [Wo] recently improved the leading constant in de Caen's Turán bound for every fixed uniformity $n \ge 3$ via Poisson insertion (note that Woo's improvement concerns fixed uniformity as $v \to \infty$, whereas our focus is large uniformity $n \to \infty$).

---

## 11. Sources, comparisons, and boundaries

The binary Property B problem goes back to Erdős and Hajnal, with classical milestones including Erdős [Er63, Er64], Erdős and Lovász [EL75], Beck [Be78], Radhakrishnan and Srinivasan [RS], Pluhár [Pl], and Cherkashin and Kozik [CK]; see also Erdős Problem #901 (`https://www.erdosproblems.com/901`). We do not determine the exact asymptotic order of $m(n; r, b)$ or of the fractional threshold.

Note that the colour-specific edge families $\mathcal{H}_i$ in Theorem 1 preserve a common global meaning for each colour; as shown by Bernshteyn and Kostochka [BK], arbitrary correspondence (DP-colouring) word matchings on each edge cannot achieve a growing multiplicative gain over $2^{n-1}$ even at $r = 2$.

To the best of our knowledge (based on a bounded literature sweep through December 28, 2026), no earlier work establishes a log-free lower bound $m(n; r, b) = \Omega_{r,b}(n^{1-1/r} (r/b)^n)$ for fixed $r \ge 3$, for general $(r:b)$ colourings, for panchromatic colourings, or with equitable prescribed class sizes, nor an explicit vertex-independent $O_q(n\log n)$ palette multiplicity for $\chi_f \le 1/q$ at order $c_q n q^{-n}$. All comparisons below are between specific published or posted statements; no exhaustive priority certification or formal machine verification of the full asymptotic proofs is claimed.

This assessment concerns the theorems, not every step of their proofs. Sections 6–9 rest on the binary argument of [CD]. We do not claim as new the use of arbitrary target weights, the step from weighted tests to one law for all targets, or the treatment of two separate families. For equal set sizes these are in [WDC]. A two-family lemma with unequal set sizes and size-dependent weights is in [CD2], where it is used to bound the number of edges needed when the number of vertices is prescribed. That note balances the colouring on part of the vertex set as a step in its proof, and does not prescribe the final class sizes. We have not checked the proofs in these two notes in full, and our proofs do not use the statements of [WDC] or [CD2]. Within the transfer argument, what we add is the simultaneous bound for unequal regular sizes, obtained with private dummy padding and a one-sided window.

### References

* **[ABS]** M. Akhmejanova, J. Balogh, and D. Shabanov, *Chain method for panchromatic colorings of hypergraphs*, Discrete Applied Mathematics **321** (2022), 72–81; DOI `10.1016/j.dam.2022.06.005`; `arXiv:2008.03827`. (Proves a fixed-palette panchromatic lower bound of order $(n/\log n)^{1-1/r} (r/(r-1))^n$; Theorem 1 removes the logarithmic loss at fixed $r$.)
* **[AL]** M. Akhmejanova and S. Longbrake, *Fractional hypergraph coloring*, Discrete Applied Mathematics **397** (2027), 16–24; DOI `10.1016/j.dam.2026.09.008`; `arXiv:2504.12430`. (Displays the fixed-palette fractional lower bound $(r b^3)^{-1/2}\sqrt{n/\log n}\,(r/b)^{n-1}$; Theorem 1 improves the polynomial exponent to $1 - 1/r$ at fixed $r, b$, while large-palette constants and parameter ranges differ.)
* **[An]** H. Antham, *Property B square-root lower bound in Lean 4*, GitHub repository `AxiomOfNull/property-b-square-root-bound-lean` (27 December 2026; unrefereed). (Independent Lean-checked proof of the binary $r = 2$ bound $m(k) \ge c\, 2^k \sqrt{k}$ for $k \ge \lceil e^{200} \rceil$ by a different route; covers $r = 2$ only and does not address $r \ge 3$, general $(r:b)$, or equitable sizes.)
* **[AS]** M. Akhmejanova and D. Shabanov, *Equitable colorings of hypergraphs with few edges*, Discrete Applied Mathematics **276** (2020), 2–12; DOI `10.1016/j.dam.2019.03.024`; `arXiv:1909.00457`. (Establishes equitable $r$-colouring at scale $(n/\log n)^{1-1/r} r^{n-1}$ for $r < (\log n)^{1/5}$; Theorem 2 removes the logarithmic loss for fixed $r$ and uniformly up to $r \le (\log n)^{1/6}$, which does not cover their full growing range.)
* **[Be78]** J. Beck, *On 3-chromatic hypergraphs*, Discrete Mathematics **24** (1978), no. 2, 127–137; DOI `10.1016/0012-365X(78)90191-7`.
* **[BK]** A. Bernshteyn and A. Kostochka, *DP-colorings of hypergraphs*, European Journal of Combinatorics **78** (2019), 134–146; DOI `10.1016/j.ejc.2019.01.011`; `arXiv:1807.08178`.
* **[CD]** OpenAI Codex and C. Davis, *A square-root lower bound for Property B*, posted 25 December 2026 (`https://itsdavis.com/solved-conjectures/results/erdos-901-property-b/rounds/`), and the linked capped second-moment note (unrefereed). (Direct mathematical source for the quantile, restarted adaptive query, stopped likelihood, capped second-moment, and integration architecture in Sections 6–9; already proves the binary $2^n \sqrt{n}$ bound with a much better constant. We add the simultaneous bound for unequal regular lengths with private dummy padding, the one-sided window ending at $1/2$, the leaf–centre flexible/reserve construction of Section 3, the uniform range $r \le n^{1/10}$, and exact balancing in Section 5. For arbitrary target weights, one law for all targets, and two separate families, see [WDC] and [CD2].)
* **[CD2]** OpenAI Codex and C. Davis, *A lower bound for Property B on a prescribed number of vertices*, GitHub repository `1337isnot1337/solved-conjectures`, commit `5b9ccb5`, 27 December 2026 (`https://github.com/1337isnot1337/solved-conjectures/blob/5b9ccb5a45f0ed8eb72972cb91c7778e0269ffc2/research/erdos-901-property-b/FINITE-PALETTE.md`) (unrefereed). (Two colours only. Its Section 1 lemma treats two signed families with set sizes in $[s, s + \Delta]$, $\Delta \le s/\log s$, under mass bounds of order $\sqrt{s}$ on both. The note reports a check by a separate OpenAI Codex session and no formal verification.)
* **[CK]** D. D. Cherkashin and J. Kozik, *A note on random greedy coloring of uniform hypergraphs*, Random Structures & Algorithms **47** (2015), no. 3, 407–413; `arXiv:1310.1368`. (Proves $m(n, r) = \Omega_r((n/\log n)^{1-1/r} r^n)$ for fixed $r$ via random greedy colouring building on [Pl]; Theorem 1 removes the logarithmic factor for every fixed $r \ge 3$.)
* **[dC]** D. de Caen, *Extension of a theorem of Moon and Moser on complete subgraphs*, Ars Combinatoria **16** (1983), 5–10. (Establishes the Turán lower bound $T(v, k, n) \ge \frac{v-k+1}{v-n+1}\binom{v}{n}/\binom{k-1}{n-1}$, which already yields a lower bound of order $n q^{-n}$ (for fixed $q$) on the unweighted independent-set threshold, with better constants than (11).)
* **[WDC]** W. Davis and OpenAI Codex, *How many edges can the greedy coloring miss?*, GitHub repository `1337isnot1337/solved-conjectures`, commit `28040e4`, 26 December 2026 (`https://github.com/1337isnot1337/solved-conjectures/blob/28040e48c4ba360593ed1ccf4dfa4c8a97df5254/research/erdos-901-property-b/DEFECTS.md`) (unrefereed). (Research candidate awaiting independent review, with no Lean verification. For equal set sizes, claims a bound for every target at once, using arbitrary target weights and finite minimax.)
* **[EL75]** P. Erdős and L. Lovász, *Problems and results on 3-chromatic hypergraphs and some related questions*, in *Infinite and Finite Sets* (Keszthely, 1973), Colloq. Math. Soc. János Bolyai, Vol. 10, North-Holland, Amsterdam, 1975, pp. 609–627.
* **[Er63]** P. Erdős, *On a combinatorial problem*, Nordisk Matematisk Tidskrift **11** (1963), 5–10.
* **[Er64]** P. Erdős, *On a combinatorial problem. II*, Acta Mathematica Academiae Scientiarum Hungaricae **15** (1964), 445–447.
* **[Go]** D. D. Goyal, *Polynomial overhead and strong explicitness for Erdős's Property B and half-set covers*, Zenodo record `25143688` (13 December 2026; unrefereed preprint); DOI `10.5281/zenodo.25143688`.
* **[Mo]** M. C. Monteiro, *Asymptotic, Local, and Extremal Bounds for Hypergraph Colouring and Property B (Erdős Problem #901)*, Palomar Registry entry `PALOMAR-2026-12-24-000080`, version 1 (24 December 2026), `https://palomar-registry.org/entry?id=PALOMAR-2026-12-24-000080&version=1`. (Lean formalization that includes the Cherkashin–Kozik $(n/\ln n)^{1-1/r} r^n$ multicolour bound.)
* **[Pl]** A. Pluhár, *Greedy colorings of uniform hypergraphs*, Random Structures & Algorithms **35** (2009), no. 2, 216–221; DOI `10.1002/rsa.20267`.
* **[RS]** J. Radhakrishnan and A. Srinivasan, *Improved bounds and algorithms for hypergraph 2-coloring*, Random Structures & Algorithms **16** (2000), no. 1, 4–32. (Establishes $m(n, 2) = \Omega(2^n \sqrt{n/\log n})$.)
* **[Wo]** J. O. Woo, *Improving de Caen's bound for Turán systems via Poisson insertion*, `arXiv:2612.38780` (2026; preprint). (Improves de Caen's leading constant for every fixed uniformity $n \ge 3$.)
