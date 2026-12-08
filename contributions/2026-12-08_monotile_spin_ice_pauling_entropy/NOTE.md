# arXiv:2612.06383 — Exact Residual Entropy of the Monotile Artificial Spin Ice and the Sign of Pauling's Error

- **Author:** Josep Batle
- **arXiv:** `2612.06383`
- **Contribution ID:** `2026-12-08_monotile_spin_ice_pauling_entropy`

## Formalized Results
Exact zero-float rational and quadratic-field $\mathbb Q(\sqrt 5)$ / $\mathbb Q(\sqrt{-3})$ verification plus 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Hat/antihat vertex & border-group linear balance (`sec:freq`): exact degree sums ($2880^\circ$ across 8 kites), Euler balance ($6$ vertices, $7$ edges), $n_{\mathrm{YS}}=2/3, n_{\mathrm{YL}}=1/3, n_T=1-4f, n_{\mathrm{cross}}=2f, n_{\mathrm{bend}}=4+2f$, and unique $\mathbb Q(f)$ solution $n_{10}=1-7f, n_3=5f, n_2=2f$ (`n10 + n3 + n2 = 1`).
2. Quadratic field $\mathbb Q(\sqrt 5)$ minimal polynomial of reflected tile frequency $f = (3 - \sqrt 5)/6$: $9f^2 - 9f + 1 = 0$ and positivity $0 < 7f < 1$.
3. Pauling entropy factor identity (`eq:pauling`): $2^{1+3f}(3/4)^{1+f} = \frac{3}{2} \cdot 6^f$ verified cleanly via exact logarithmic exponents and integer powers at $f$-multiples.
4. Exact frustrated-loop triangle equivalence (`prop:triangle`, all 16 states when $\beta = \alpha$) and decorated-star Kac-Ward not-all-equal indicator (`eq:naestar`) $\frac{3}{8}\sum_{\sigma=\pm 1}\prod_{k=1}^3(1 + \frac{i}{\sqrt 3}\sigma s_k) \in \{0, 1\}$ over all $8$ triples $(s_1,s_2,s_3) \in \{\pm 1\}^3$.
