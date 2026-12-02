# Sweep #315 — Exponential Lower Bounds on Exact Stabilizer Rank: Tight LP-Dual Isosceles Pythagorean Sharpening of Theorem 1 (2^{n/384} -> 2^{n/325}, +18.2%, Square-Root-Free) & Exact Proposition 1 Convex-Dual Audit (`arXiv:2612.02236`)

- **Date (UTC):** 2026-12-02T12:58:33Z
- **Original author(s):** Yinchen Liu & Huanyi Zhou ([arXiv:2612.02236](https://arxiv.org/abs/2612.02236))
- **Contribution:** `contributions/2026-12-02_stabilizer-rank-exponential-bounds-lp-dual-isosceles-pythagorean-sharpening-and-pauli-dual` (#296)
- **Verification:** Python `0/0/0` (`61f49ff2c09ac0c9`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `3` axiom-free)
- **Key verified results:**
  - **Tight LP-Dual Isosceles Generalization of Theorem 1:** for arbitrary isosceles $ABC$ ($|CA|=|CB|=1, |AB|=s\in(0,2)$), dual weights $\lambda_A=\lambda_B=\frac{s}{2+s}, \lambda_C=\frac{2-s}{2+s}$ tightly bound every tripartite stabilizer state on $V_{k+1,k,2k}$ by $\frac{4k+s}{2+s}$, yielding witness gap $\frac{2-s}{2+s}+\frac{W}{2+s}\log_2(1-2^{-2k(2-\sqrt{4-s^2})/W})$.
  - **Square-Root-Free Pythagorean Sharpening `1/384 -> 1/325` (`+18.15%`, ZERO-AXIOM Lean 4):** the rational Pythagorean triple $(28,45,53)$ ($s=56/53, h=90/53, W=146/53$) at $k=19$ ($t=76$) certifies $\chi(|T\rangle^{\otimes n}) \ge 2^{n/325}$ using ONLY Theorem A (and even at equilateral $s=1$, $k=20$ improves `1/384` to `1/329`).
  - **Exact Proposition 1 Legendre-Dual Frontier & Finite-$n$ Lagrangian Coset Audit:** certifies $t_B=t_C=\frac{1+\sqrt{1-t_A}}{2}$ dual to $\omega_{\mathbb{C}}(1,t,1)=1+t+\frac{1}{4t}$, proves $a-\frac{1}{2}+\frac{1}{16a}\in(0.06562,0.06563)>1/16$ axiom-free in Lean 4, and exhaustively audits all `3, 15, 135` Lagrangian subspaces for $n=1,2,3$.
