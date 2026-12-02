# Hector Pasten's Subexponential `abc` Bound ($\log\log c \ll \frac{\log R}{\log\log R}$): Exact Evaluation-Injectivity Verification, Sharpened `K = D + q - 1` Degree-Drop Threshold, Multi-Index Binomial & $Q$-Adic Core, and Sharp `m = 2` Range Bound

## Original Author Attribution & Provenance

- **Source paper:** Hector Pasten (Pontificia Universidad Católica de Chile & CENIA), *"A bound related to the $abc$ conjecture"*, [arXiv:2612.02284](https://arxiv.org/abs/2612.02284) (2026).
- **Original author's core contributions (strictly credited to Hector Pasten):**
  - Unconditional subexponential bound $\log \log c \ll \frac{\log R}{\log \log R}$ (equivalently $\log c \le R^{\kappa / \log\log R}$) for coprime positive integers $a + b = c$ with $R = \mathrm{rad}(abc)$, improving Stewart–Yu ($\log\log c \ll \log R$) and Zhang ($\log\log c = o(\log R)$), via weighted-degree polynomial evaluation injectivity (`Lemma 2.1`), a $Q$-adic binomial determinant height inequality (`Lemma 3.1`), and an Erdős–Turán arc-distribution lemma (`Lemma 4.1`).

## Our Formally Verified Algebraic/Combinatorial Core & Sharp Thresholds (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Exact Evaluation-Injectivity Verification & Sharpened `K = D + q - 1` Degree-Drop Threshold (`pasten_degree_drop_sharp_threshold`):**
   - Proved universally for all $D, q, r, \nu \in \mathbb{N}$ ($q \ge 1$) that $r + \nu \ge D + q - 1$ ALREADY forces $q \lfloor r/q \rfloor + \nu \ge D$ (sharpening Pasten's Lemma 2.1 truncation threshold $K = D + q$ by `1` to $K = D + q - 1$, while confirming $K = D + q$ yields strict $\ge D + 1$).
   - Constructed the exact rational evaluation matrices $\mathcal{P}_D \to \mathbb{Q}^V$ for $(m, q) \in \{(2,2), (2,3), (3,2)\}$ under both $K = D + q$ and $K = D + q - 1$, verifying full column rank $= \dim \mathcal{P}_D$ over exact $\mathbb{Q}$.
2. **Exact Multi-Index Binomial Expansion, $Q$-Adic Divisibility & Parity-Split Bound (`pasten_binomial_absorption_identity`, `pasten_parity_split_injection_bound`):**
   - Proved universally $\binom{y}{\nu}\binom{\nu}{\beta} = \binom{y}{\beta}\binom{y-\beta}{\nu-\beta}$ for all $\beta \le \nu \le y$ (the exact combinatorial engine of Lemma 3.1's line-369 expansion of $C_\beta(s)$), verified exact $Q^{D - |\beta|}$ divisibility of the subtracted remainder in $\mathbb{Z}_{(Q)}$, and certified the parity-split injection $\nu = 2\beta + \eta$ proving $N_0 \le (m+1) 2^m N_1$.
3. **Exact Sharpness of Section 5.4's Height-Range Bound `<= 4` at `m = 2` (`pasten_height_range_sharp_at_m2`):**
   - Proved universally for all $m \ge 2, q \ge 1$ that $2 + \frac{2}{m} + \frac{K}{2mq} = \frac{5}{2} + \frac{3}{m} \le 4$, attaining **exact equality if and only if $m = 2$**, together with $n(x) = x + \lceil K/2 \rceil \ge 0$ on $S = V \cup (V + e')$ and exact Parseval orthogonality for Lemma 4.1 (`sum_{r=1}^A |S_b(r)|^2 <= A N gcd(A, b)`).
4. **Gentle LaTeX Audit Note:** Line 385 reads *"the first sum has `N_!` terms"* (minor typo for `N_1`).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_pasten_abc_subexp_core.py`](src/verify_pasten_abc_subexp_core.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 43ae23422a0bc84c`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/PastenABCSubexpCoreSharp.lean`](lean/PastenABCSubexpCoreSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
