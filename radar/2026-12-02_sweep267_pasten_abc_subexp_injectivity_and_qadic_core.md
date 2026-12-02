# Sweep #267 — Hector Pasten's Subexponential `abc` Bound ($\log\log c \ll \frac{\log R}{\log\log R}$): Exact Algebraic & Combinatorial Core (`arXiv:2612.02284`)

- **Date (UTC):** 2026-12-02T07:43:22Z
- **Original author:** Hector Pasten ([arXiv:2612.02284](https://arxiv.org/abs/2612.02284))
- **Contribution:** `contributions/2026-12-02_pasten-abc-subexp-injectivity-sharp-k-threshold-binomial-qadic-and-m2-range` (#246)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 43ae23422a0bc84c`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - Exact evaluation-injectivity certification (`6/6` full-rank matrices for $(m,q)\in\{(2,2),(2,3),(3,2)\}$) and sharpened degree-drop threshold $K = D + q - 1$ (one tighter than $K = D + q$).
  - Universal binomial absorption identity $\binom{y}{\nu}\binom{\nu}{\beta} = \binom{y}{\beta}\binom{y-\beta}{\nu-\beta}$, exact $Q^{D-|\beta|}$ divisibility, and parity-split injection $N_0 \le (m+1)2^m N_1$.
  - Exact sharpness proof of Section 5.4 range bound $2+2/m+K/(2mq) = 5/2+3/m \le 4$ (equality iff $m=2$), Lemma 4.1 Parseval orthogonality, and gentle audit note on line 385 (`N_!` -> `N_1`).
