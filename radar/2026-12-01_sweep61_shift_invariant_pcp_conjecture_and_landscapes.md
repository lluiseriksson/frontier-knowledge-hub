# Radar Sweep #61 (2026-12-01) — Shift-Invariant Functions with the Polynomial Composition Property (`arXiv:2611.41513v1`)

- **Date:** 2026-12-01
- **Sweep / Contribution / Opportunity:** Sweep #61 / Contribution #71 / `OPP-2026-12-01-79`
- **Target paper:** Björn Kriepke, *"Shift-invariant functions with the polynomial composition property"* ([`arXiv:2611.41513v1`](https://arxiv.org/abs/2611.41513), `math.CO`, Nov 2026).
- **Relevant `lluiseriksson` repositories:** `combinatorics-boolean-fourier-entropy`, `algebraic-combinatorics-codes-designs`.
- **Anti-overlap check:** 100% disjoint from Erdős #86 (`HypercubeC4`, `pc-main`), Yang–Mills (`lenovo-ym`), and all 70 prior hub contributions.

## Four Complete Unconditional Resolutions Delivered

1. **Main Conjecture (`arXiv:2611.41513`, p. 103) — COMPLETELY PROVED for ALL $m \ge 2$, ALL $n \ge 1$ (both $m \nmid n$ and $m \mid n$), and ALL bifix-free $w \in \{0,1\}^m$:**
   - Proved the **12-line Universal Term-by-Term Bifix-Free Consistency Criterion**: for every subset $I \subseteq \mathbb{Z}/n\mathbb{Z}$, $\left|\bigcap_{i \in I} E_i(w)\right|$ equals $2^{n-|P(I)|}$ if the word-independent geometric condition $\mathrm{Compat}_{m,j,n}(I)$ holds and $0$ otherwise.
   - Circular Inclusion-Exclusion immediately implies $|\ker(\gamma_j^{(w)})| = z^{(m)}(j,n) + 1$ for every $m, j, n, w$, settling the permutation case ($m \nmid n$).
   - Extended to $m \mid n$ ($n = km$): $\mathbb{F}_2^n \setminus \ker(\gamma_k^{(w)}) = \bigsqcup_{r=0}^{m-1} A_{n,r}(w)$, where each invariant block is conjugated to $(I + S)$ on $\mathbb{F}_2^k \setminus \{0\}$, giving identical cycle-length multisets AND identical pre-periodic counts for all $m \mid n$, while exposing the sharp rooted-tree attachment refinement at $(m,n) = (3,6)$ (`001` fixed-point in-degrees `{1: 18, 4: 1}` vs `011` `{1: 16, 2: 3}`).
2. **Open Problem 6 (`arXiv:2611.41513`, p. 265) — LITERAL STATEMENT REFUTED + COMPLETE UNCONDITIONAL DICHOTOMY PROVED:**
   - Refuted literal $(2) \Rightarrow (1)$ via minimal conserved counterexample $c = 0*10$ ($\operatorname{supp}(c) = \{-1, 1, 2\}$, ALL $q \in \{-1, 1, 2\}$) + exhaustive audit of 448 landscape-index pairs (`20` quasi-conserved, `46` conserved counterexamples, `0` other solutions).
   - Proved unconditionally in 10 lines over $\mathbb{F}_2^\mathbb{Z}$ for ALL finite-support two-sided landscapes: $c \circ (\mathrm{id}+c) = c + c^{(q)} \odot S^q c \iff ((c,q) \text{ quasi-conserved}) \vee (c \text{ conserved} \wedge c^{(q)} \odot S^q c = \mathbf{0})$.
3. **Open Problem 1 (`arXiv:2611.41513`, p. 41) — COMPLETELY RESOLVED (AFFIRMATIVE — GENERAL & SHIFT-INVARIANT):**
   - Exact order-2 nilpotent full $\alpha_0 \in \{0,1\}$ PCP characterization ($\gamma_1(0) = 0, \gamma_1^2 = 0, \gamma_1 \circ (\mathrm{id}+\gamma_1) = \gamma_1$), minimal $n=3$ witness $(0,0,x_0 x_1)$, arbitrary-order non-nilpotent direct-sum family $(0, Q(u), Lw)$, and **shift-invariant degree-4 conserved landscape $c = 0*110$** over $\mathbb{F}_2^\mathbb{Z}$ and $\mathbb{F}_2^n$ ($n \ge 5$).
4. **Open Problem 3 (`arXiv:2611.41513`, p. 102) — COMPLETELY RESOLVED (RATIONAL UNIVARIATE / NON-D-FINITE BIVARIATE):**
   - Fixed-$n$ univariate $\sum_{j \ge 1} z^{(m)}(j,n)\mu^j = P_{m,n}(\mu)/(1-\mu)$ is always rational of degree $\le \lceil n/m \rceil$ with explicit telescoping numerator and exact rational limit GF $\mathcal{Z}_\infty^{(m)}(\lambda)$.
   - Bivariate $F^{(m)}(\lambda,\mu)$ is **not rational, not algebraic, and not even D-finite** over $\mathbb{C}(\lambda,\mu)$, proved via exact $\mathcal{B}_j^{(m)}(1/2) = 1 - 2^{-(m-1)j}$ and $\mathcal{B}_j^{(m)}(1/2 + 2^{-(m-1)j}) \ge 1$ giving exponential pole convergence $0 < \xi_{j,m} - \tfrac{1}{2} \le 2^{-(m-1)j}$.

## Artifacts & Verification
- Monograph: [`contributions/2026-12-01_shift-invariant-pcp-conjecture-and-landscapes/NOTE.md`](../contributions/2026-12-01_shift-invariant-pcp-conjecture-and-landscapes/NOTE.md)
- Verifier: [`contributions/2026-12-01_shift-invariant-pcp-conjecture-and-landscapes/src/verify_shift_invariant_pcp.py`](../contributions/2026-12-01_shift-invariant-pcp-conjecture-and-landscapes/src/verify_shift_invariant_pcp.py) (`OVERALL: ALL PASS`, SHA-256 `f641ef1f494a5d8d6413c7238105be563129b8fcc8cfb0c2c6c50a74ffdfec73`)
- Lean 4.36.0: [`contributions/2026-12-01_shift-invariant-pcp-conjecture-and-landscapes/lean/ShiftInvariantPCP.lean`](../contributions/2026-12-01_shift-invariant-pcp-conjecture-and-landscapes/lean/ShiftInvariantPCP.lean) (`-DwarningAsError=true`, `EXIT 0`, `0 sorry`, `0 warnings`, **`17/17` zero `Classical.choice`**).
