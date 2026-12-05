# Cycle #477 — arXiv:2203.13476 (`Improved Lower Bounds for Multicolour Ramsey Numbers using SAT-Solvers`)

**Author:** Fred Rowley (formerly Lincoln College, Oxford)
**Source:** [arXiv:2203.13476](https://arxiv.org/abs/2203.13476) (`NDSATT5.tex`, Nov 2026 revision)

## Key Findings & Independent Verification

1. **Constructive Cyclic Graph Verification & SAT Template Lifting (`sec:3`, `sec:5`, `eq:f100-f104`):**
   - Explicitly constructed Paley cyclic graphs $Q_5$ (`(3,3; 5)`), $Q_{17}$ (`(4,4; 17)`), and **Kalbfleisch's $(6,6; 101)$ graph $Q_{101}$** directly from quadratic residues mod $p$, proving by exact clique enumeration that both color classes have $\omega = 5$ (zero $K_6$) and constructing its generic $2m-1 = 201$ triangle-free template coloring `(6,6,3; 201)`.
   - Audited Rowley's $M = 2n + t$ SAT template lifts against Eq. `(f102)`: `(5,5; 41) -> (5,5,3; 93)` ($t = 11 > -1$, beating `2*41-1 = 81`), `(6,6; 101) -> (6,6,3; 235)` ($t = 33$, beating `201`), and `(5,5,5; 453) -> (5,5,5,3; 977)` ($t = 71$, beating `905`).
   - Proved algebraic invariance of the generic $2m - 1$ template formula and verified Song's product bound `Eq. (f106)` & Abbott's special case $R_r(5) \ge (R_r(3) - 1)^2 + 1$.
2. **XXER Quadrupling Bounds for $R_3(8) \ge 6534$ and $R_3(9) \ge 15041$ (`sec:7`, `Nov 2026 correction`):**
   - Verified `16 * 940 = 15,040 => R_3(9) >= 15,041` from cyclic `(3,8,8; 940)`-graphs.
   - Independently verified the November 2026 correction for $R_3(8)$: applying two XXER quadruplings to the `(3,7,7; 673)`-graph yields a `(9,8,8; 10768)`-graph (`16 * 673 = 10,768`) whose color-1 vertex degree (`d_1 = 202 < R(7,7)`) maps to `9 * 202 + 7 * 673 + 4 = 6,533`; removing a vertex's color-1 neighborhood yields an induced `(8,8,8; 6533)`-graph, proving $R_3(8) \ge 6,534$.
3. **Asymptotic $\Gamma(k)$ Bounds & Author Erratum Caught on Line `273` (`sec:6`):**
   - Verified in exact integer squares/cubes (zero floats) that $\sqrt{234} \in (15.297, 15.298)$ (`235 - 1 = 234` for 2-color template compounding).
   - **Erratum in `NDSATT5.tex:273`:** Line `273` prints `$\Gamma(5) \ge \sqrt{1428} = 9.919\dots$`, whereas `9.9193...^3 = 976 = 977 - 1` (`9919^3 < 976 \cdot 10^9 < 9920^3`) comes from Table 1's 3-color template `(5,5,5,3; 977)` (`(977-1)^{1/3}`), while `(5,5,5,3; 1429)` gives $1428^{1/3} > 11.26$ (and Abbott's $R_r(5) \ge (R_r(3)-1)^2 + 1$ with $\Gamma(3) \ge 3.280$ gives $\Gamma(5) \ge 10.762$). Also noted duplicated phrase `"with results with results"` on line `194`.
