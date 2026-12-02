# Radar Sweep #345 — Exact Quadratic Exponent of $c^3=0$ Finite-Chain t-Norms, Optimal Checkerboard, Robbins Collapse & Archimedean Compression (`arXiv:2612.01228`)

- **Date:** 2026-12-02
- **Target Paper:** Amir Saki & Usef Faghihi, *"The growth and enumeration of triangular norms on finite chains"*, [`arXiv:2612.01228`](https://arxiv.org/abs/2612.01228)
- **Contribution:** `#327` (`contributions/2026-12-02_finite_chain_tnorms_sharp/`)
- **Opportunity ID:** `OPP-2026-12-02-373`
- **Verification:** `verify_finite_chain_tnorms_sharp.py` (`python -W error`, zero-float exact $\mathbb{Z}/\mathbb{Q}$, `OVERALL: ALL PASS`, SHA-256 `5b30974ebfbe8e42ae6ad913b9a6a5736565951e04f547b3c2c81d2cead63646`) + `FiniteChainTnormsSharp.lean` (`20/20` Lean 4.36.0 theorems, `LEAN_EXIT=0`, `2.78s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

## Key Upgrades
1. **Exact Quadratic Exponent of $b_n$ (`2.7807×` Upgrade Over Thm 2.1):** Proved exact Andrews–Macdonald telescoping $P(d,u)/P(d,u-1) = \prod_{i=1}^d \frac{i+d+u-1}{2i+u-2} \ge \frac{d+u}{u}$ (zero-loss difference bound) and exact limit $\lim n^{-2}\ln b_n = I(\alpha^*) \approx 0.1070796$ at unique maximizer $\alpha^* \in (0.370, 0.371)$ with unique inflection point $1 - 1/\sqrt{17}$ (zero-float certified $> 2.75\times$ at $1/3$ via $5^{50} > 3^{36}\cdot 2^{59}$ and $> 2.78\times$ at $3/8$).
2. **Optimal Elementary Checkerboard ($q=2$, `9/8×` Thm 2.1):** Proved $\frac{q}{2(q+2)^2} \le \frac{1}{16}$ (unique max at $q=2$), yielding $2^{\lfloor(h+1)^2/4\rfloor}$ valid $c^3=0$ tables (exponent $\frac{\ln 2}{16}$, zero plane partitions).
3. **Robbins Exponent Collapse (`8.72×` Narrower Window, `36.0× -> 2.44×`):** Proved exact Robbins exponent $\frac{1}{2}\ln\frac{27}{16} \approx 0.261624$ (`5.299×` tighter than $2\ln 2$), collapsing the $\ln a_n / n^2$ window from $[0.03851, 1.38629]$ to $[0.10708, 0.26162]$ (zero-float ratio $< 2.45\times$).
4. **Archimedean Power-Filtration Sandwich, $U \times U$ Compression & Zero-Semigroup Extensions:** Proved universal $x_{i+j+1} \le T(a,b) \le x_{i+j-1}$, exact reconstruction from $(f, T|_{U\times U})$, exact Catalan $|G(S_0^{(c)})| = C_c > 2^{c-1}$ ($c\ge 4$), and exact closed-form extension count $\mathrm{ext}(S_0^{(c)}) = (c+6)\cdot 2^{c-3}$ ($c \ge 3$).
