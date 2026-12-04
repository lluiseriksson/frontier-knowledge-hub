# Audit & Verification Note — arXiv:2612.05587

**Title:** Refuting the Set Cover Conjecture via Decision Sparsification  
**Authors:** Lin Chen, Yuchen Mao, Guochuan Zhang (Zhejiang University)  
**arXiv ID:** `arXiv:2612.05587` (`cs.DS` / `cs.CC`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #327 (**`5,500 / 5,500` Lean Milestone**)  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **CONDITIONAL PASS (Self-Contained Sparsifier & Log-Width `char 2` Algorithm: CLEAN PASS; Fixed-Width `SeCoCo` Refutation: CONDITIONAL ON UNVERIFIED IMPORTED BLACK BOXES)**

Crucial architectural separation directly verified in `main.tex` (1,015 lines):
1. **Self-Contained Unconditional Core (`Sections 3 & 5` — VERIFIED CLEAN PASS):**
   - **Canonical Cost & Replacement Lemma (`Def 3.1`, `Lem 3.2`, `T1`–`T6`):** Assigning $c_i = 2^m + 2^{i-1}$ guarantees strictly injective subset costs ($\sum_{i\in P}2^{i-1} < 2^m$), cardinality optimality ($|P|<|Q| \implies \cost(P)<\cost(Q)$), and the hereditary Replacement Lemma: every subfamily $P \subseteq \cC^\star$ is the unique canonical optimal cover of its union $S_P$.
   - **Decision Sparsifier (`Thm 3.5`, `Cor 3.6`, `T7`–`T10`):** Building the $\ell$-uniform hypergraph $\cH$ from minimal DP covers of all $|X| \le k\ell$ (`e(\cH) \le V = \binom{n}{\le k\ell}`) and branching recursively on a minimum-degree vertex (`deg_min <= l*e/M < binom(B-1, l-1)` whenever $M > B \ge \ell$ and $e \le \binom{B}{\ell}$) yields at most $V$ lists of size $\le \ell\lceil V^{1/\ell}\rceil$, containing $\cC^\star$. Tested end-to-end across synthetic Set Cover instances with 100% cover recovery.
   - **Logarithmic-Width `char 2` Interpolation (`Thm 1.1(iii)`, `Section 5`, `T11`–`T20`):** Self-contained over $\mathbb{F}_2$ (does NOT use imported black boxes). Verified square-zero swap algebra $N_j^2 = (I + \Pi_j)^2 = 0$, $I - M_{<R} = \Pi_*\sum_{|A|\ge R}\prod_{j\in A}N_j$, rank bound (599) on concrete hypercube grids ($Q=4,6$), and exact rational `Fraction` verification of Table `(732–733)` parameters:
     - $c = 0.0169, \theta = 0.0000629, \rho = 0.474 \implies \kappa(s,\rho) < 0.999980 < 1$ and $H(\theta) + \gamma(\rho) < 0.99999292 < 0.999993$.
     - $c = 1/64, \theta = 0.00005, \rho = 0.47 \implies \kappa(s,\rho) < 0.994884 < 1$ and $H(\theta) + \gamma(\rho) < 0.9994874 < 0.99949$.
2. **Conditional Dependency Disclosure (`Section 2.3`, lines 254–265 + `% TODO` line 213):**
   - `Corollary 1.2` (deterministic refutation of `SeCoCo` at fixed width) and `Theorem 1.1(i)–(ii)` **depend explicitly** on external unverified black-box manuscripts (`[oai, anth]`: deterministic $2^{O(N/\sqrt{\log N})}$ Sparse 3-SAT & rational interpolation). Note also a minor leftover `% TODO(before submission)` comment at lines 213–216 regarding citation cross-checks to `[kt]`.

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_set_cover_sparsifier.py`):**
   - End-to-end deterministic Set Cover decision sparsifier implementation (`canonical_dp` + `hypergraph_cliques` + `short_lists`), exact $\mathbb{F}_2$ rank verification of `(I - M_{<R})|_T`, and exact zero-float `Fraction` rational series verification of Table `(732–733)` (`s`, `\kappa`, `H(\theta)+\gamma(\rho)`), emitting SHA-256 JSON certificate.
2. **Lean 4.36.0 Formalization (`lean/SetCoverSparsifier.lean`):**
   - Zero-dependency constructive 20-theorem proof (`T1`–`T20`) formalizing canonical binary-encoding uniqueness & Replacement Lemma inequality, DP optimality step, binomial Pascal-absorption identity `B * binom (B-1) (l-1) = l * binom B l` & clique-branching degree invariant `T7`, ownership indicator sum `\sum (2b-1)b^j`, `char 2` swap matrix involution $N_j^2=0$, and exact integer bounds matching `0.999993` & `0.99949`, compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`).
