# arXiv:2612.06348 (`cs.CC`, `math.CO`) — Counting Temporal Homomorphisms from Partially Ordered Patterns

- **Title:** Counting temporal homomorphisms from partially ordered patterns: Connected quotients and bounded total cycle rank
- **Author:** Michal Čertík (The World Bank Group)
- **arXiv ID:** `2612.06348`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Connected Quotient Width Criterion (`thm:intro-criterion`, `lem:quotient-minor`):** For a temporal pattern $P=(H,R,\theta)$, the incidence graph $T(P)$ has vertex set $V(H) \sqcup R$ and $|E(H)| + 2|E(H)| + |E(\mathrm{Cov}(R))|$ edges. Every connected isotone partition $C=(C_1,\dots,C_m)$ defines a static quotient $Q_C$ satisfying $\mathrm{cqw}(P) \le \mathrm{tw}(T(P))$, and unbounded $\mathrm{cqw}(P)$ implies $\#\mathrm{W}[1]$-hardness for both weak and strict temporal homomorphism counting on simple hosts.
2. **Signed Chain Detector & Strict Reciprocity (`lem:flag`, `lem:flag-disconnected`, `lem:strict-poly`):** Weighting part edges to sum to $0$ with no proper zero-weight subset yields an alternating sum over chains of negative-weight subsets that evaluates to $1$ on every connected poset and $0$ whenever a partition splits into incomparable pieces. Strict semantics stretch each time class to $s$ timestamps and evaluate at $s=-1$, yielding sign $(-1)^{|R|}$ independent of fiber sizes.
3. **Bounded Total Cycle Rank Dichotomy & Toadwidth–Treewidth Equivalence (`thm:intro-classification`, `thm:intro-width`, `prop:intro-stars`):** When $\mathrm{Cov}(R)$ has total cycle rank at most $d$, $\mathrm{cqw}(P)$ and $\mathrm{tw}(T(P))$ are jointly bounded ($\mathrm{Cov}(R)$ degeneracy $\delta \le \max(2, d+1)$; forest cover gives $\mathrm{tw}(T(P)) \le 27k-1$, while refining cycles takes at most $2(2^d-1)$ splits). A star-bijection height-2 family shows unbounded toadwidth does not force hardness when $\mathrm{cqw}(P) \le 2$.

## Verification Artifacts
- Exact Python verifier: `verify_temporal_hom_connected_quotients.py` (pure stdlib `Fraction` zero-float checks for incidence/quotient combinatorics, strict order polynomial interpolation at $s=-1$, alternating chain detector cancellation, and cycle-rank degeneracy/split bounds).
- Formal Lean 4.36.0 module: `lean/TemporalHomConnectedQuotients.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
