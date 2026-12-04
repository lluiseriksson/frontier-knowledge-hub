# Audit & Verification Note — arXiv:2612.04863

**Title:** The $(1+1.745928)$ Bound in Goldbach's Problem via a Quadratic Refinement of Chen's Weight  
**Authors:** Jianzhao Wang, Taoyu Zhu, Xidan Song  
**arXiv ID:** `arXiv:2612.04863` (`math.NT`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #328  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **CLEAN PASS** — all arithmetic reductions, quadratic Chen weight pointwise inequalities (`Lemma 5.1`), Lichtman/Rosser level margins, four-mark product certificates (`Prop 4.1`), Eulerian-normalized high-rank correction certificate (`J < 0.473563690`), Table 1 signed component combination (`L > 5.20025515`), and the exact 8-term arctanh certificate at $b = 93241/125000 = 0.745928$ verify identically under zero-float `Fraction` arithmetic and constructive Lean 4.36.0 proofs.

Key components audited and independently verified (`Goldbach_1745928_V9.4_EN.tex`, 742 lines):
1. **Quadratic Refinement Weight & Decomposition (`Lemma 5.1`, `Eq 5.3`–`5.5`, `T1`–`T6`):**
   - Exact pointwise verification of $W - E \le 7\cdot \mathbf{1}_{\Omega\le 2}$ across every rank $\Omega \le 2$ (`r=0,1,2`, where $r=0, d=2$ cancels to $7 - 8 + \binom{2}{2} = 0$, $r=1$ gives $4-2t \le 2$, and $r=2$ gives $0$).
   - Exact term-by-term coefficient verification of the quadratic $\binom{v_2}{2} = \binom{d-r}{2}$ identity `(5.5)`: `(6 S_1 + S_2 - 4 S_3 - 2(S_4+S_5+S_6) - S_7 + 2 S_8 + 2 S_9 + S_{10} + S_{BB})/7`.
   - Checked `Table 1` rounded 6-decimal component endpoints (`3640177/700000 ≈ 5.200252857`, differing by `2.29e-6` due to outward 6-digit rounding of the 11 components, consistent with line 607 stating `L > 5.20025515` uses the unrounded rational endpoints).
2. **Exact Certificate Numerics & Directed Cutoff `b = 0.745928` (`Sections 4, 6, 7, 8`, `T7`–`T14`):**
   - Exact check `U_* - G_4 = 287597313627080056845369/42220962575000000000000 - 14492987501/500000000000 < 6.78273257 = K` (`slack = 9.08e-9`).
   - Exact check `J = 396966088350619/838252800000000 < 0.473563690` (`slack = 4.61e-10`).
   - Exact 8-term arctanh upper series `(8.3)` at `z = (1 - b)/(1 + b) = 31759/218241` proves `L - KJ > 1.98819` (`> 1.9881998`) and `L - K(J + log_hi(1/b)) > 1/400000` (`> 2.58e-6 > 2.5e-6`), and confirms zero-crossing bracket `(0.745927704, 0.745927705)`.
3. **Lichtman Level Margins, Below-Half BV Bounds & Eulerian Cube Weights (`Sections 3, 4, 7`, `T15`–`T20`):**
   - Exact check of all coarse/below-half exponent bounds (`sigma+beta < 1/2`, `2*mu < 1/2`, `tau+alpha < 1/2`, `2*beta < 1/2`, `5*rho < 1`, `(8+2*theta)*rho < 2` at `rho=19/96, theta=7/32`) and exact boundary tightness `v(rho) = 3*rho` (`57/64 - (3/2)*19/96 = 19/32 = 3*rho`) on `(0, rho]`.

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_goldbach_1745928_quad_chen.py`):**
   - Pure stdlib `Fraction` & exact integer arithmetic (`0` floats, `0 float()`), checking quadratic weight `Lemma 5.1` across all occupation tuples `Omega <= 11`, exact rational certificates `(U_*, G_4, K, J)`, 8-term `arctanh` proof of `(1 + 1.745928)` & `1.98819`, crossing bracket `(0.745927704, 0.745927705)`, Eulerian numbers for `k=3..11`, and Lichtman inequalities, emitting SHA-256 JSON certificate.
2. **Lean 4.36.0 Formalization (`lean/Goldbach1745928QuadChen.lean`):**
   - Zero-dependency constructive 20-theorem proof (`T1`–`T20`) formalizing `Lemma 5.1` (`T1`–`T4`), `(5.5)` weight algebra (`T5`), exact `U_* - G_4 < K` & `J < 0.473563690` (`T6`–`T8`), `L - KJ > 1.98819` & cleared `D_b > 1/400000` (`T9`–`T11`), below-half BV & Lichtman margin inequalities (`T12`–`T18`), and `v(rho) = 3*rho` endpoint laws (`T19`–`T20`), compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`).
