# LP-Dual Isosceles Pythagorean Sharpening & Convex-Dual Audit for Exact Stabilizer Rank

- **Original Paper:** Yinchen Liu & Huanyi Zhou (Tsinghua University), *"Exponential lower bounds on exact stabilizer rank of magic states"*, [arXiv:2612.02236](https://arxiv.org/abs/2612.02236) (Dec 2026).
- **Attribution & Scope:** All credit for proving the first unconditional-on-coding exponential exact stabilizer rank lower bounds $\chi(|T\rangle^{\otimes n}) \ge 2^{n/384}$ (Theorem 1, via OpenAI's planar Euclidean spectral points Theorem A and the controlled-SWAP witness $|\Psi_k\rangle$) and $\chi(\bigotimes_{j=1}^n |\psi_j\rangle) \ge 2^{0.0656 n} > 2^{n/16}$ (Proposition 1, via semidirect-sum spectral inequalities and rectangular matrix multiplication exponents) belongs to **Yinchen Liu and Huanyi Zhou**. This note provides an independent zero-float pure-$\mathbb{Q}$ audit and Lean 4.36.0 formalization (`0 Classical.choice`, `0 sorry`) of both bounds, sharpens Theorem 1's exponent from `1/384` to **`1/325`** (**`+18.15%`**, using ONLY Theorem A and a **square-root-free** rational Pythagorean triangle!), and certifies the exact Legendre-dual frontier and finite-$n$ stabilizer $Y$-free coset structure of Proposition 1.

## Verified Results & Sharpenings

1. **Exact Tight LP-Dual Generalization of Theorem 1 to Arbitrary Isosceles Triangles (`tripartite_stabilizer_lp_dual_isosceles`):**
   - For $|\Psi_k\rangle \in V_{k+1,k,2k}$, the qubit counts $(a,b,c) = (k+1,k,2k)$ are asymmetric, so forcing an equilateral triangle ($s = 1$) in Theorem 1 is suboptimal.
   - For ANY isosceles triangle $ABC$ with $|CA|=|CB|=1$, $|AB|=s \in (0,2)$ ($W_0 = 1 + s/2$), the dual weights $\lambda_A = \lambda_B = \frac{s}{2+s}$, $\lambda_C = \frac{2-s}{2+s}$ satisfy all four tripartite stabilizer normal-form constraints tightly ($\lambda_A + \lambda_B + \lambda_C = 1$), yielding $\log_2 \phi(|s\rangle) \le \frac{4k+s}{2+s}$ and exact witness gap:
     $$\log_2 \frac{\phi(|\Psi_k\rangle)}{\max_{|s\rangle} \phi(|s\rangle)} \ge \frac{2 - s}{2 + s} + \frac{W}{2 + s}\log_2\!\left(1 - 2^{-2k(2 - \sqrt{4 - s^2})/W}\right), \qquad W = s + \sqrt{4 - s^2}.$$
2. **Square-Root-Free Rational Pythagorean Sharpening of Theorem 1: `1/384 -> 1/325` (`+18.15%`, ZERO-AXIOM Lean `decide`):**
   - Choosing the exact Pythagorean triple $(28, 45, 53)$ ($s = 56/53, h = 90/53, W = 146/53$ — **zero irrational square roots!**) at $k = 19$ ($t = 76$ $T$-gates) yields exact rational penalty exponent $E = 304/73$ and proves **$\chi(|T\rangle^{\otimes n}) \ge 2^{n / 325}$** for every $n \ge 1$ (`pythagorean_28_45_53_theorem1_325_cert`, ZERO axioms, purely from Theorem A!).
   - Even within the authors' own equilateral triangle ($s = 1$), optimizing $k$ from `16` to `20` ($t = 80$) already tightens `1/384` to **`1/329`** (`equilateral_k20_329_cert`, ZERO axioms).
3. **Exact Legendre-Dual Frontier & Finite-$n$ Stabilizer $Y$-Free Coset Audit of Proposition 1:**
   - Certifies the exact Legendre dual of $\omega_{\mathbb{C}}(1, t, 1) = 1 + t + \frac{1}{4t}$ ($t \in [1/2, 1]$) as the achievable symmetric spectral frontier $t_B = t_C = \frac{1 + \sqrt{1 - t_A}}{2}$ ($t_A \in [0, 3/4]$) (`vw_legendre_dual_frontier`), and proves `127/306 < log2(4/3) < 149/359` $\implies a - \frac{1}{2} + \frac{1}{16a} \in (0.06562, 0.06563) > \frac{1}{16}$ (`proposition1_exact_rate_cert`, ZERO axioms).
   - Exhaustively audits all $3$, $15$, and $135$ Lagrangian subspaces of $\mathbb{F}_2^{2n}$ for $n = 1, 2, 3$, certifying the exact maximally balanced $Y$-free Pauli coset partitions `[2,1]`, `[3,2,2,2]`, and `[5,4,3,3,3,3,3,3]`, confirming how stabilizer states rapidly approach Proposition 1's Jensen ceiling $2^{n(1-t_A)} 3^{n t_A}$.

## Artifacts
- Pure-$\mathbb{Q}$ verifier: [`src/verify_stabilizer_rank_sharp.py`](src/verify_stabilizer_rank_sharp.py)
- Lean 4.36.0 formalization: [`lean/StabilizerRankSharp.lean`](lean/StabilizerRankSharp.lean)
