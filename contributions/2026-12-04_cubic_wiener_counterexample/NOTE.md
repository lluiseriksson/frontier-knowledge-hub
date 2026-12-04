# Cubic Counterexample to the Minimum-Diameter Wiener Conjecture: Full Independent Audit, $k = 6$ $\Gamma$-Orbit Extension & General $(r, D)$ Multi-Radius Short-Cycle Penalty

- **Paper:** Mark Vladimir Prizmic, *A cubic counterexample to the minimum-diameter conjecture for the Wiener index of regular graphs*, `arXiv:2612.04745` (`math.CO`, 2026).
- **Date:** 2026-12-04
- **Verification:** Pure-stdlib zero-float Python verifier (`src/verify_cubic_wiener_counterexample.py`, `OVERALL: ALL PASS`, `15,693 ms`, SHA-256 `325952a2b08c33579080537d2f24416757f605b0c36d16925598dba1fdd31049`) + 20-theorem zero-dependency constructive Lean 4.36.0 proof (`lean/CubicWienerCounterexample.lean`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## 1. Summary of Target Paper (`arXiv:2612.04745`)

Refuting the 2016 conjecture of Knor, Škrekovski, and Tepeh that minimum Wiener index among $r$-regular $n$-vertex graphs is always attained at minimum possible diameter, the paper proves:
1. For $(r, n) = (3, 36)$, minimum diameter is $4$, Moore lower bound is $\W^*(3, 36) = 1926$, every diameter-$4$ cubic graph satisfies $\W(G) \ge 1929$, yet the explicit girth-$7$, diameter-$5$ cubic graph $H_{36}$ attains $\min \W = 1928$ (Theorem 1.1).
2. Cubic graphs of girth $\ge 7$ and diameter $\le 4$ exist iff $n \in \{24, 26, 28, 30, 32, 34, 38\}$, leaving $n = 36$ as the unique gap (Theorem 1.2).
3. Exact minimum Wiener indices for cubic $n \in \{24,\dots,38\}$ and quartic $19 \le n \le 41$ (Theorem 6.1), and verification of the chemical-graph regularity conjecture for all $5 \le n \le 41$ (Corollary 6.2).

---

## 2. New Results & Full Independent Audits Beyond `arXiv:2612.04745`

### Result A (NEW Generalization & Sharpening of Lemma 2.4): Universal $(r, D)$ Multi-Radius Short-Cycle Wiener Penalty

Lemma 2.4 proved $\W(G) \ge \W^*(3, n) + 3$ for cubic ($D = 4$) graphs of girth $\le 6$ using only the single outer radius $k = 3$. Summing collision defects $c(\ell, k) = \#\{i : \max(1, \ell - k) \le i \le \min(k, \ell - 1)\}$ across **all** affected radii $1 \le k \le D - 1$ yields a universal theorem for every degree $r \ge 3$ and every Moore diameter $D \ge 3$ (formalized constructively in Lean `T4`–`T8`):

> **Theorem (General $(r, D)$ Multi-Radius Short-Cycle Penalty).** Let $G$ be an $r$-regular graph ($r \ge 3$) on $n$ vertices with $M_{D-1}(r) < n \le M_D(r)$ ($D \ge 3$). If $G$ has girth $\ell \le 2D - 2$, then
> $$\W(G) - \W^*(r, n) \;\ge\; \left\lceil \frac{\ell}{2} \sum_{k=1}^{D-1} c(\ell, k) \right\rceil \;\ge\; D - 1.$$
> - For $D = 4$ (cubic $22 < n \le 46$), this recovers Lemma 2.4 (`+3` at $\ell = 6$) while strictly sharpening shorter girths: $\ell = 5 \implies \Delta\W \ge \mathbf{5}$, $\ell = 4 \implies \Delta\W \ge \mathbf{8}$ ($2.67\times$ sharper), $\ell = 3 \implies \Delta\W \ge \mathbf{6}$ ($2\times$ sharper).
> - For $D = 3$ (quartic $17 < n \le 53$), girth $\le 4$ forces $\W(G) \ge \W^*(4, n) + \mathbf{2}$ (and $+3$ for triangles), proving that any potential quartic counterexample at $\W = \W^* + 1$ must have girth $\ge 5$.

### Result B (Independent $\Gamma$-Orbit Re-Enumeration + NEW $k = 6$ Extension of Lemma 4.1)

Without using any external library, we rebuilt the full $|\Gamma| = 3! \cdot 2^3 \cdot 2^6 = 3,072$ automorphism group of the depth-$3$ cubic tree $T_{22}$ and independently enumerated all girth-$\ge 7$ leaf-graph orbits:
- **$k = 0..5$:** exact match `[1, 1, 5, 15, 47, 100]`, total = **`169`** (100% independent verification of Lemma 4.1).
- **NEW extension to $k = 6$** (the exact maximum $e_{33} \le (46 - 34)/2 = 6$ regime for $n = 34$, Lean `T11`–`T12`): **`171`** $\Gamma$-orbits (`340` total orbits for $k \le 6$).

### Result C (Complete Pure-Stdlib Audit of All 9 Appendix Graphs)

- **$H_{36}$ (Appendix A):** Decoded BOTH the explicit 54-edge list and the `graph6` string — confirmed vertex-by-vertex identical, 3-regular, **3-connected** (all $\binom{36}{2} = 630$ vertex-pair deletions remain connected), girth `7`, diameter `5`, **`14` heptagons** (via Lemma 3.1(ii)), **`|\operatorname{Aut}(H_{36})| = 2`** (exact backtracking), distance distribution `{1:54, 2:108, 3:216, 4:250, 5:2}`, $\W(H_{36}) = 1928$, far pairs `{(2,22), (25,32)}`, transmissions `32 × 107 + 4 × 108`.
- **Appendix B (all 8 other graphs):** Decoded & certified `cubic36_diam4_W1932` (girth `6`, diam `4`, $\W = 1932$) and all `7` transmission-minimal cubic graphs (`n = 24, 26, 28, 30, 32, 34, 38`, all girth `7`, diam `4`, transmission-regular $4n - 37$, $\W = 708, 871, 1050, 1245, 1456, 1683, 2185$).

---

## 3. Verification Artifacts

- **Python Verifier:** [`verify_cubic_wiener_counterexample.py`](src/verify_cubic_wiener_counterexample.py) — `OVERALL: ALL PASS` (`15,693 ms`).
- **SHA-256 Certificate:** [`cubic_wiener_counterexample_cert.json`](certificates/cubic_wiener_counterexample_cert.json) — `325952a2b08c33579080537d2f24416757f605b0c36d16925598dba1fdd31049`.
- **Lean 4.36.0 Formalization:** [`CubicWienerCounterexample.lean`](lean/CubicWienerCounterexample.lean) — 20 constructive theorems (`T1`–`T20`), zero imports, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`.
