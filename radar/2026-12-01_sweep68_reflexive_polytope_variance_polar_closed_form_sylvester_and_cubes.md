# Frontier Radar #67 (Sweep #67) — Variance of Reflexive Polytopes (`arXiv:2611.41076v1`): Universal Polar-Simplex Formula, All-147 4D Proof of Conjecture 3.10(2), All-$n$ Sylvester Telescoping Law, & All-$n$ Resolution of Example 3.7

- **Date:** 2026-12-01
- **Sweep:** `#67` (`Contribution #77`, `OPP-2026-12-01-85`)
- **Primary Source:** Antoine Douai, *On the lower bounds of the variance of a reflexive polytope*, [`arXiv:2611.41076v1`](https://arxiv.org/abs/2611.41076v1).
- **Package:** [`contributions/2026-12-01_reflexive-polytope-variance-polar-closed-form-sylvester-and-cubes/NOTE.md`](../contributions/2026-12-01_reflexive-polytope-variance-polar-closed-form-sylvester-and-cubes/NOTE.md)

## Headline Results
1. **Universal Exact Polar-Simplex Variance Closed Form & Exhaustive All-147 4D Proof:** Proves $r_{\Delta^*(q)} = \frac{1}{12}(1 - \frac{\sum q_j^2}{M^2} + \frac{2}{M^2}\sum_{a<b} q_a q_b(g_{ab}^2 - 1))$ for ALL $n \ge 2$ (reproducing all 18 rows of Table 3 + Props. 3.9 & 3.12 in microseconds), and exhaustively enumerates all 147 reduced reflexive 4-simplices to prove $P_{\max}(4) = \Delta^*(1,1,12,28,42)$ ($r = 13/252$) is the **unique global minimizer** over all 147 polar 4-simplices.
2. **All-$n \ge 4$ Exact Closed Form & Telescoping Sylvester Law:** Proves $r_{P_{\max}}(n) = \frac{1}{12}(1 - \sum_{k=1}^{n-1} s_k^{-2} + (s_n-1)^{-2})$ and $r_{P_{\max}}(n) - r_{P_{\max}}(n+1) = \frac{1}{6 s_n (s_n - 1)} > 0$ for every $n \ge 4$, locking $r_\infty = \frac{1}{12}(1 - \sum_{k=1}^\infty s_k^{-2}) > 0.051494965 > 1/20$ (confirming Remark 3.11 along $P_{\max}(n)$ for all $n \ge 4$).
3. **All-$n \ge 2$ Resolution of Example 3.7 ($r_{[-1,1]^n} = 1/12$) & Exact Cartesian Product Law:** Ehrhart reciprocity in $u = k + 1/2$ yields $r_P = \frac{1}{12} + \frac{2}{n(n-1)}\frac{c_{n-2}}{e_n}$, immediately proving $r_{[-1,1]^n} = 1/12$ for all $n \ge 2$ and the exact Cartesian product law $(n+m)(n+m-1)(r_{P\times Q} - 1/12) = n(n-1)(r_P - 1/12) + m(m-1)(r_Q - 1/12)$.
4. **Exact HHK Parabola Exclusion Certification ($n = 4, 5$):** Certifies the exact linear intersection identity `2448*(h1 + 4)` in $n = 4$ and critical slope equivalence `r5 >= 1/30` in $n = 5$.

## Verification Artifacts
- **Python (pure stdlib, AST `0/0/0`, `python -W error`):** [`verify_reflexive_polytope_variance.py`](../contributions/2026-12-01_reflexive-polytope-variance-polar-closed-form-sylvester-and-cubes/src/verify_reflexive_polytope_variance.py) — `OVERALL: ALL PASS`, `SHA256-16: 45e952bf68f285c3`.
- **Lean 4.36.0 (`-DwarningAsError=true`, `2.68s`, `0 sorry`, `0 warnings`, `0 Classical.choice`):** [`ReflexivePolytopeVariance.lean`](../contributions/2026-12-01_reflexive-polytope-variance-polar-closed-form-sylvester-and-cubes/lean/ReflexivePolytopeVariance.lean) — 4/4 headline theorems verified.
