# A Counterexample to DG Version of Han's Conjecture (Liu–Shen, `arXiv:2512.12460`)

- **Cycle:** `959`
- **Date:** `2026-12-06`
- **Paper:** *A counterexample to DG version of Han's conjecture* (`Weyl3.tex`)
- **Authors:** Yeqin Liu, Yu Shen
- **ArXiv:** `2512.12460` (`math.RA`, `math.AG`, `math.KT`)
- **Primary Lemma:** `liu_shen_counterexample_dg_han_conjecture`
- **Verification:** `OVH Python (verify_liu_shen_counterexample_dg_han_conjecture.py, -W error) + Lean 4.36.0 (LiuShenCounterexampleDgHanConjecture.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Counterexample to DG Han's Conjecture (`Theorem theorem-main-intro`):**
   Over any field $k$ of characteristic $0$, there exists a finite-dimensional DG $k$-algebra $B$ whose total Hochschild homology $\mathrm{HH}_*(B) = \bigoplus_{n \in \mathbb{Z}} \mathrm{HH}_n(B)$ is finite-dimensional (nonzero in only finitely many degrees), yet $B$ is **not** homologically smooth over $k$ ($B$ is not a perfect left $B^e$-module).
2. **Weyl Algebra Finite-Cell Compactification Construction:**
   The first Weyl algebra $A_1 = k\langle x, \partial \rangle / (\partial x - x \partial - 1)$ is homologically smooth (quasi-isomorphic to a finite-cell DG algebra) with finite-dimensional $\mathrm{HH}_*(A_1)$, yet not proper. Applying Efimov's smooth categorical compactification gives $\mathcal{P}\mathrm{erf}(A_1) \simeq \mathcal{E}/\mathcal{S}$ where $\mathcal{E}$ is smooth & proper with a full exceptional collection and $\mathcal{S} = \langle S \rangle$, whose finite-dimensional DG endomorphism model $B$ retains finite-dimensional $\mathrm{HH}_*(B)$ via localization while failing smoothness.
3. **Internal vs. External Submodule Quasi-Isomorphism (`Lemma lemma-M+-`):**
   For any graded submodule $N \subseteq M$ of a DG $A$-module $(M, d_M)$, the inclusion $N_- = \{m \in N \mid d_M(m) \in N\} \hookrightarrow N_+ = N + d_M(N)$ is a quasi-isomorphism (acyclic quotient $N_+/N_-$).
