# Fixed-Center Pseudocircle Circularizability Dichotomy (Collinear Convex QCQP vs. Minimal $n=3$ Non-Convexity/Disconnectedness) and Explicit Finite-Radius Construction for Penny-Arrangements

- **Target Paper:** Lukas Bachmann, Lucas Meijer, Tillmann Miltzow, Rosna Paul, Soeren Terziadis, & Sofia Vazquez Alferez, *"What can you draw with one coin? $\exists\mathbb{R}$-completeness of Penny-Arrangements"*, `arXiv:2611.41704` (`cs.CG`, `math.CO`).
- **Hub Contribution:** Contrib #163 / Sweep #162 / `OPP-2026-12-01-186`.
- **Verification Status:** `OVERALL: ALL PASS` (`verify_penny_arrangements_sharp.py`, pure-stdlib zero-float exact $\mathbb{Q}$ / integer `isqrt`, SHA-256 `cb48efbb915db5bfd4dda24bfac673f9599c314c7b92ae55de2057398aae2314`) + zero-dependency Lean 4.36.0 (`PennyArrangementsSharp.lean`, `6/6` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1/6` **0-axiom**).

---

## Summary of Unconditional Results

`arXiv:2611.41704` proves $\exists\mathbb{R}$-completeness of `Penny Arrangement` via a sandwich-pair reduction from `Stretchability` (using a non-constructive $\lim_{r\to\infty}$ outer-crossing argument) and poses an explicit **Open Problem** (lines 567–571): what is the complexity of **Fixed-Center Pseudocircle Circularizability** (fixed centers $p_1,\dots,p_n$, variable radii $r_1,\dots,r_n$)? We establish a sharp structural dichotomy for the Open Problem AND make the paper's finite-radius construction completely explicit and machine-verified:

### 1. Structural Dichotomy for the Paper's Explicit Open Problem (Lines 567–571)
Changing variables to squared radii $u_i := r_i^2 > 0$, every pairwise radical axis $L_{ij}: 2\langle p_j - p_i, x - p_i\rangle = d_{ij}^2 + u_i - u_j$ and every non-collinear radical center $O_{ijk}(u) = L_{ij} \cap L_{ik}$ is **exact affine-linear in $u$**:
- **Collinear Fixed Centers — Polynomial-Time Convex QCQP:** When $p_i = (x_i, 0)$ are collinear, every cyclic intersection-order constraint around $c_i$ is a **strict linear inequality** $h_{ij}(u) < h_{ik}(u)$ (`collinear_radical_order_midpoint_preserved` in Lean) and every pairwise crossing constraint $|h_{ij}(u) - x_i|^2 < u_i$ is a **strict convex quadratic inequality** in $u$. Hence **all complete collinear fixed-center arrangements reduce to a strict convex QCQP (solvable in polynomial time!)** — verified on a live 5-circle collinear arrangement where midpoint convexity holds identically.
- **Minimal $n = 3$ Simultaneous Non-Convexity in BOTH $r$-Space and $u=r^2$-Space + Slice Disconnectedness:** For non-collinear centers, the triple-overlap boundary $\|O_{ijk}(u) - p_i\|^2 = u_i$ is a **paraboloid** in $u$: triple overlap ($T_-$: $F(u) < 0$) is convex, while no-triple-overlap ($T_+$: $F(u) > 0$) is **reverse-convex**! On the 5–5–6 integer acute triangle $p_0 = (0,0), p_1 = (3,4), p_2 = (-3,4)$ (circumradius $25/8$), the exact rational witnesses
  $$r_A = \left(\frac{13}{4},\, 4,\, \frac{9}{4}\right), \qquad r_B = \left(\frac{13}{4},\, \frac{9}{4},\, 4\right)$$
  both satisfy all 3 pairwise crossings and $F(u_A) = F(u_B) = +\frac{34393}{589824} > 0$ ($T_+$), whereas **BOTH** their $r$-space midpoint $r_M = (13/4, 25/8, 25/8)$ (`F = -43095/262144 < 0`) **AND** their $u$-space midpoint $u_M = (676, 674, 674)/64$ (`F = -50623/65536 < 0`) strictly lie in $T_-$! Furthermore, the constant-perimeter slice $r_0 = 13/4, r_1 + r_2 = 25/4$ disconnects $T_+$ into two mirror components ($r_1 > r_2$ vs. $r_1 < r_2$). Certified with **0 axioms** in Lean (`fixed_center_n3_nonconvex_both_spaces`), demonstrating why non-collinear fixed-center circularizability escapes linear/convex methods (in sharp contrast to fixed-center disk intersection graphs noted on line 571).

### 2. Explicit Finite-Radius Bound $r > \frac{4 R_B^2}{3\delta}$ & Live 8-Circle 48-Crossing Verification of Section 3.3
- **Explicit inner-arc bound (replacing lines 400 & 441's non-constructive "large enough"):** Setting normal offset $\eta = \delta/4$ and $r > \frac{4 R_B^2}{3\delta}$ guarantees via the sagitta inequality $r - \sqrt{r^2 - s^2} \le s^2 / r$ (`inner_arc_sagitta_algebraic` & `explicit_inner_radius_threshold` in Lean) that every arc point inside $B(0, R_B)$ stays strictly within distance $\delta$ of its bisector line $b_i$.
- **Exact outer-intersection parallelogram identity & cardinality:** Formalized $\|r(\mathbf{u}_i + \mathbf{u}_j) - r\mathbf{u}_i\|^2 = \|r(\mathbf{u}_i + \mathbf{u}_j) - r\mathbf{u}_j\|^2 = r^2$ (`outer_intersection_parallelogram_identity`, line 498) and the $2n-2$ block-sum identity (`outer_order_count_2n_minus_2`, lines 361–367).
- **Live 8-circle exact realization:** Constructed 4 general-position lines with exact Pythagorean-triple unit normals (`slopes -4/3 < -5/12 < 5/12 < 4/3`) and 8 equal-radius circles ($R = 100{,}000$, $\eta = 1/1000$), computed all `48` crossings (`24` inner + `24` outer) with zero-float `10^{18}`-scaled integer square-root brackets, and verified 100% exact cyclic order agreement with Section 3.2 on all 8 circles!

---

## Reproduction

```powershell
python -W error contributions/2026-12-01_penny_arrangements_open_problem_and_radius_sharp/src/verify_penny_arrangements_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_penny_arrangements_open_problem_and_radius_sharp/lean/PennyArrangementsSharp.lean
```
