# Cycle #518 — Riemann Hypothesis for Pure Higher-Rank Zeta Functions in Genus $g \ge 3$ (`hexagon:2612.00486`)

- **Paper:** *The Riemann hypothesis for pure higher-rank zeta functions of curves of genus at least three* ([`hexagon:2612.00486v1`](https://hexagonmath.org/abs/2612.00486))
- **Author:** Christopher D. Long (`ORCID: 0009-0002-7614-381X`)
- **Target Theorems, Analytic/Algebraic Identities & Finite Certificates Audited:**
  1. **Functional Equation & Boundary Winding (`Sec. 1–2`, lines 98–215):**
     - Verified the Weng–Zagier / Mozgovoy–Reineke composition formula `eq:WZ` and termwise symmetry `C_{n,k}(T) = Q^g T^{2g} C_{n,m-k}(1/(QT))`, plus normalized rank-2 reflection `u(z) - z^{2g+1} u(1/z)` (`Prop. 2.2`).
  2. **Rank 3, $\mathbb{F}_9$ Plane Quartic Counterexample & Rank 4 (`Sec. 3–4`, lines 218–690):**
     - Independently verified all rational bounds for ranks 3 and 4: `140/99 < sqrt(2)`, `(L, e)` margins for `(g >= 5, q = 2)` and `(g = 4, q = 2)`, $\rho(2) < 39/49 < 4/5$, $Kx \le 896/1875 < 1/2$, Rouché margin `896/979 < 1`, $\tau(2) < 8/15$, `mu(q^2+1) < 1/3`, and the exact real-part cancellation identity `(q+1) Re((1-qz)/(1-q^2z)) - 1 = q(q^2+1)(1 - cos theta) / ((q+1)|1-q^2z|^2)`.
     - Confirmed **Remark 3.1 (`lines 320–339`)** for the smooth plane quartic $x^4+y^4+z^4=0 / \mathbb{F}_9$: $P(T) = (1+3T)^6$, $\lambda = 81/117649$, $(117649/b)U(1/81) > 0$, $(117649/b)U(2/81) < 0$, and $D(T) \neq 0$ on $[1/81, 2/81]$, witnessing a genuine zero inside $|T| < 1/9$ ($\operatorname{Re} s > 1/3$) in the half-sum numerator.
  3. **Ranks $n \ge 5$, Exact Rational Phase Bounds & Tail Contraction (`Sec. 5`, lines 694–1354):**
     - Verified the Gaussian $t$-binomial recurrence & $K_{ij}(q)$ identity across `1 <= i <= j <= 6`, `beta_{11}(2) = 288/361`, `C_0 = 13(10/3)^6`, composition split bound `k(j-k) >= j-1`, exponent balance `[u - 2u(n-u)] - (3-2n) <= 0`, and exact rank-20 tail sum `I_{20} + B_{20} = 445859375 / 1019215872 < 1/2`.
     - Executed all 3 phase scripts in `anc/` (`verify_phase.py`, `check_phase_independent.py`) checking 17 `(g,q,n)` error margins and `262,143` direct compositions (`EXIT=0`).
  4. **Exceptional $(g,q) = (3,2)$ Sextics & Shifted-Cubic Equivalence (`Sec. 6–7`, lines 1356–1551):**
     - Independently verified all `215` candidate ordinary Weil inputs $\times 4$ ranks (`n in {3,4,5,6}`) = `860` strict sextics (`verify_sextics.py`, `check_sextics_independent.py`, `rank3_crosscheck.py`), plus exact algebraic equivalence of the five margins `(M_1, M_2, M_3, M_4, M_5)` with nonnegative shifted-cubic coefficients of $R(2\sqrt Q + y)$ and $-R(-2\sqrt Q - y)$.

## Source Inspection (`weng-higher-rank-zeta.tex`, `1,630` lines + `5` `anc/` Python scripts)
- Audited the full TeX source (`lines 1–1630`) and ran all 5 bundled exact-rational verification scripts (`VP_EXIT=0`, `VS_EXIT=0`, `CPI_EXIT=0`, `CSI_EXIT=0`, `R3C_EXIT=0`). All inequalities, rational endpoint comparisons, and polynomial identities match the paper text cleanly with zero discrepancies.
- Formalized the core polynomial symmetries, shifted-cubic root-containment equivalence, $\mathbb{F}_9$ quartic half-sum sign flip, and rational/exponent estimates constructively in Lean 4.36.0 (`20` theorems, `0` axioms — resolving the author's provenance note that the preprint had not yet been formalized in a proof assistant).

## Verification Artifacts
- Independent pure-stdlib zero-float algebraic, rational, $\mathbb{F}_9$ quartic, Gaussian $t$-binomial, and 215/860 sextic audit: [verify_pure_rank_zeta_rh.py](verify_pure_rank_zeta_rh.py)
- Zero-axiom Lean 4.36.0 formalization (`20` theorems): [PureRankZetaRH.lean](PureRankZetaRH.lean)
