# arXiv:2611.39150 — Base Dependence and Lowness for Kolmogorov--Loveland Randomness

- **Author**: Bj{\o}rn Kjos-Hanssen
- **arXiv ID**: `2611.39150` (math.LO / cs.CC; MSC 2020: `03D32, 68Q30`)
- **Contribution Directory**: `contributions/2026-12-05_kl_randomness_base_lowness/`
- **Lean Theorems Added**: `20` (cumulative MSI hub total: `8,960`, zero `sorry`, zero warnings, zero `Classical.choice`/`Quot.sound`)

## Core Results Verified
1. **Base-$4$ vs Base-$2$ Separation of KL-Randomness (`thm:main`, `prop:easy`, `cor:strict`)**: Establishes that base-$b$ KL-randomness implies base-$b^k$ KL-randomness (`lem:sim`, via pair-respecting strategies `2a_i, 2a_i+1`), whereas there exists a real KL-random in base $4$ that is **not** KL-random in base $2$ ($\rho'$ places Liu--Meng $\mathbb F_2$ parity constraints alternately on $2\N$ via even-pool steering `w_1+w_2=3/4 > 1/4` and on $2\N+1$ via parity transfer `G+1`, making both halves $X_0, X_1$ non-ML-random and applying the splitting theorem `cor:split`).
2. **Arithmetical Upper Bounds on Separation (`thm:eff`)**: Effectivizes the Liu--Meng construction across the arithmetical hierarchy: uniform totalized strategies (`\emptyset`), query coordinate limits (`0''`), $L^1$ weak limits (`0'''`), clopen $H_i$-approximations, stage blocks $(S_j, B_j, y_j)$, and rational cylinder measures $\rho[\sigma]$ computable in $0^{(4)}$, and a KL-random non-ML-random sequence computable in $0^{(5)}$ via binary $4^{-n}$-measure halving.
3. **Complete Solution to Nies's Lowness Problem (`thm:lowklr`, `thm:hyp`, `cor:klrsr`)**: Proves $\Low(\KLR) = \Low(\KLR, \CR)$ is exactly the class of computable sets, and $\Low(\KLR, \SR)$ is the class of computably traceable sets. For any non-computably-dominated $g$, replacing Liu--Meng's unbounded horizon search by the pool program's horizon `V(r)` (`lem:horizon`) guarantees $p_j$ halts in $\le g(r_j)$ steps, placing $\supp\rho$ inside a relative Schnorr test `(U^g_{m+2})_{m\ge 1}` (`lem:test`).

## Independent Computational & Formal Audit
- **Zero-Float Exact Rational Verifier (`verify_kl_randomness_base_lowness.py`)**:
  - Audits the bi-directional base-$4 \leftrightarrow$ pair-respecting binary martingale conversion (`lem:sim`) across all `4^4 = 256` length-4 transcripts, confirming exact capital equality and conditional fairness $d(v0)+d(v1)=2d(v)$.
  - Verifies parity-pool weight steering (`3/4` vs tail `< 1/4`), half-test summation `< 2^{-m}`, and Schnorr time-bounded test bounds (`(2+\sqrt 2) < 7/2 < 4` via `2 < 9/4`, exact rational `< 2^{-m}` measure sums).
  - Builds an explicit full-row-rank `3 x 5` $\mathbb F_2$ linear system $B x = y$, confirms exact $2^{5-3}=4$ uniform coset sizes over all $32$ assignments, verifies non-drop conditional probabilities equal $2^{-r}=1/8$, confirms minimizer existence $\Phi(y^*) \le \mathbb E_y[\Phi(y)]$, and tests doubly-halved measure preservation $\ge 4^{-n}$.
- **Constructive Lean 4.36.0 (`KLRandomnessBaseLowness.lean`)**:
  - 20 constructive theorems covering base-$4$ digit injectivity, pair-respecting fairness splitting, parity-pool disjointness, binary program count bounds (`lem:test`), rational upper bounding `2 + \sqrt 2 < 4`, constructive average-minimizer extraction on lists (`lem:horizon`), $4$-way measure halving (`thm:eff`), contravariant lowness inclusions, and $\mathbb F_2$ coset cardinality $2^{n-r}\cdot 2^r = 2^n$.
