# Notes on arXiv:2612.08507 — Weighted-$0$-Antimagic Labelings for Graphs with $\delta(G) \ge 7$

- **arXiv ID:** `2612.08507`
- **Title:** *Weighted antimagic labelings of graphs of minimum degree at least seven*
- **Domain:** Graph Theory / Combinatorial Nullstellensatz / Additive Labelings (`math.CO`)

## Core Mathematical Structure Verified

1. **Improvement from $\delta \ge 1663$ (Eccles 2016) to $\delta(G) \ge 7$ (`thm:main`, `conj:min-degree-three`):**
   A graph $G = (V, E)$ with $m$ edges is weighted-$0$-antimagic if for every integer vertex weight vector $w : V \to \mathbb{Z}$, there exists a bijection $\phi : E \to [m]$ such that weighted vertex sums $w(v) + \sum_{e \ni v} \phi(e)$ are pairwise distinct across all $v \in V$. Improving Eccles' constant threshold $\delta \ge 1663$ down to $\delta(G) \ge 7$, this work leaves only $3 \le d_{\min} \le 7$ open, grounded by the sharp $K_{2,2}$ weighted counterexample (`Matamala 2018`) where unweighted shore sums $\{3, 7\}$ and $\{4, 6\}$ collide upon adding $1$ to a shore.

2. **Permutation Nullstellensatz & Star-Forest Residue Separation (`lem:permutation`):**
   Using Combinatorial Nullstellensatz over $\mathbb{F}_p$, any nonzero polynomial $P$ vanishing on all permutation sums $S(A) = \{\sum_{i=1}^N \pi(i)a_i\}$ of an affinely spanning sequence $A \subset W$ ($\dim W = d$) satisfies $\deg P \ge N - d$, with equality requiring both $p \mid N$ and $\sum a_i = 0$. Reserving $t$ terminal star-forest edges $\{3, 6, \dots, 3t\}$ plus $2t$ control edges leaves $H$ labeled by $\{3t+1, \dots, m\}$, separating leaf sums cleanly via $\lfloor s/3 \rfloor \equiv \eta + k \pmod{t+1}$ and distinguishing centers via modulo-$3$ residue signing.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_weighted_antimagic_deg_seven.py` (`python -W error`, exact combinatorics verifying $K_{2,2}$ weighted obstruction, Hall/residue modulo-$3$ floor separation $\lfloor s/3 \rfloor$, finite graph constructive weighted-$0$-antimagic labelings, and $\mathbb{F}_p$ Nullstellensatz degree lower bound, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/WeightedAntimagicDegSeven.lean` (`20` constructive `Init`-only theorems in `namespace WeightedAntimagicDegSeven`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
