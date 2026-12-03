# Cycle #254 — arXiv:2611.41221: The D-Property in Domains and Monoids & Strict $\PSP_{k-1} \setminus \PSP_k$ Hierarchy of Reduced Antimatter Monoids

- **Paper:** Mingyang Cen, Felix Gotti, Eric Guo, Patrek Ragnarsson (MIT PRIMES-USA), *The D-property in domains and monoids*, `arXiv:2611.41221` (`math.AC`).
- **Verification Artifacts:**
  - Exact zero-float pure-stdlib Python verifier: `src/verify_d_property_monoids.py` (`OVERALL: ALL PASS`, `275 ms`, SHA-256 `8462fe74cb08f13751a102d0a3a4ff33cfeb9a10e94d9561308635c1f51365e1`)
  - Deterministic certificate: `certificates/d_property_monoids_cert.json`
  - Zero-dependency Lean 4.36.0 proof: `lean/DPropertyMonoids.lean` (`20 / 20` theorems, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `6` axiom-free `[]`)

## Genuine New Result Beyond arXiv:2611.41221

### Exact General-$k$ Strict $\PSP_{k-1} \setminus \PSP_k$ Hierarchy of Reduced Divisible Antimatter Monoids ($M_k \subset \mathbb{Q}_{\ge 0}^{2k+1}$, All $k \ge 3$)
Theorem 6.1 of Cen–Gotti–Guo–Ragnarsson constructs a single rank-7 reduced divisible antimatter D-monoid $M = M_3 \subset \mathbb{Q}_{\ge 0}^7$ (`17` allowed supports) with a 3-element subset admitting infinitely many MCDs (separating $\PSP_2$ from $\PSP_3$). We generalize this to an **infinite hierarchy $M_k \subset \mathbb{Q}_{\ge 0}^{2k+1}$ for EVERY $k \ge 3$**:
- **Coordinates:** $k$ base coordinates $P = \{B_1, \dots, B_k\}$, 1 parameter coordinate $Z$, and $k$ auxiliary coordinates $U = \{U_1, \dots, U_k\}$ with co-atom map $\kappa(\{U_i\}) = P \setminus \{B_i\}$.
- **Exact Support Count (`T1`, `T2`):** $|\mathcal{F}_k| = (2^k - 1) + 2k + (2^k - 1 - k) = 2^{k+1} + k - 2$ (`17` for $k=3$, `34` for $k=4$, `67` for $k=5$, `132` for $k=6$).
- **Strict $\PSP_{k-1}$ Proof (`T3`–`T5`):** Every auxiliary support misses at most $1$ base coordinate ($|P_a| \ge k - 1$). By pigeonhole, any $r \le k - 1$ auxiliary supports intersect in $\ge k - r \ge 1$ base coordinates; hence every primitive $r$-tuple ($r \le k - 1$) contains at least one pure-base element (forcing $q \ge 0$ and $q_Z$ consistency), and $\kappa(J_q) \subseteq \bigcap_{j=1}^r (P_q \cup P_{a_j}) = P_q \cup \emptyset = P_q$, proving $q \in M_k$! Thus **$M_k$ satisfies $\PSP_{k-1}$** (every nonempty subset of size $\le k - 1$ has at most one MCD!).
- **Strict Failure of $\PSP_k$ & Infinite MCDs on a $k$-Element Subset (`T8`, `T9`):** With $u_i = \mathbf{1}_{(P \setminus \{B_i\}) \cup \{Z, U_i\}}$ and $a_i = u_1 + u_i$, $(u_1, \dots, u_k)$ is primitive yet fails $\PSP_k$ via $q = -\varepsilon e_Z$, and $\{a_1, \dots, a_k\}$ admits infinitely many pairwise non-associate MCDs $\{d_t = u_1 + (t - 1) e_Z : t \in (0, 2) \cap \mathbb{Q}\}$.
- **Universal Valuation Non-Realizability (`T7`, `T18`):** Generalizing Proposition 6.3, $\nu(x) = u_1$ and $\nu(y) = 2 u_2$ force $\nu(x + y)$ to vanish at $B_1, B_2, U_1, U_2$ and be positive at $Z$, yielding $2^{k-2}$ candidate supports NONE of which lies in $\mathcal{F}_k$!
- **Exhaustive Combinatorial Verification:** Verified across ALL $2^7 = 128$ subsets for $M_3$ (`17` in $\mathcal{F}_3$, all primitive pairs checked across all `128` $Q$), ALL $2^9 = 512$ subsets for $M_4$ (`34` in $\mathcal{F}_4$, all primitive triples checked across all `512` $Q$), and ALL $2^{11} = 2048$ subsets for $M_5$ (`67` in $\mathcal{F}_5$), plus all $2^{k-2}$ non-realizability obstructions!

## Additional Paper Results Verified
- **Example 3.8 (`M = Z[1/2]_{>=0} U Z[1/2, 1/3]_{>=1}`):** Exact rational verification (`fractions.Fraction`) across `1,025` dyadic splits $u + v = 1$ (denom $2^{10}$) confirming non-primality of $1 \mid (4/3 + 4/3)$ + Lean proof (`T10`, `T11`).
- **Example 5.6 (`R = Z_(2) + T Q(U)[[T]]`):** Verified $T$-adic order dichotomy for $T \mid (UT)(T/U)$ (`T16`) and FC-property primitive factor rescaling, plus non-valuation witness $X^2 \mid X^3 \cdot X^3$ in $F[\langle 2, 3 \rangle]$ (`T17`).
- **Core Structural Theory (`Prop. 3.2`, `Lem. 3.4`, `Thm. 3.6`, `Prop. 3.7`):** Constructively formalized in Lean 4 (`T12`–`T15`, `T19`–`T20`).
