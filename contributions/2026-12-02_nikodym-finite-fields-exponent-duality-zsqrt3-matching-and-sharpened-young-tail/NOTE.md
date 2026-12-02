# The Nikodym Set Problem over Finite Fields ($|N_{\min}| = q^d - q^{d - 2^{1-d} - o(1)}$): Upper/Lower Exponent Duality, Exact $\mathbb{Z}[\sqrt{3}] \to \mathbb{F}_{193}$ Product Matching, and Sharpened Young Tail Bound

## Original Author Attribution & Provenance

- **Source paper:** Ting-Wei Chao (MIT), Zach Hunter (ETH Zürich), Cosmin Pohoata (Emory), Hung-Hsun Hans Yu (Princeton) & Shengtong Zhang (Stanford), *"The Nikodym Set problem over finite fields"*, [arXiv:2612.02415](https://arxiv.org/abs/2612.02415) (2026).
- **Original authors' core contributions (strictly credited to Chao, Hunter, Pohoata, Yu & Zhang):**
  - Complete determination of the exact power-saving exponent for finite-field Nikodym sets over prime fields $\mathbb{F}_q^d$: $q^d - C_d q^{d - 2^{1-d}} \le |N_{\min}(\mathbb{F}_q^d)| \le q^d - q^{d - 2^{1-d} - o(1)}$, via Hilbert/Hilbert–Samuel polynomial cutting on irreducible varieties (upper bound) and mixed-digit totally-real number-field product induced matchings (lower bound).

## Our Formally Verified Algebraic Core & Sharpening (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Universal Upper-Bound/Lower-Bound Exponent Duality (`nikodym_upper_lower_exponent_duality`):**
   Formally proved for all $d \ge 2$ that the exact power-saving exponent $\alpha_d = d - 2^{1-d}$ simultaneously satisfies:
   - the Bézout polynomial-cutting recurrence $\alpha_{d-1} + (d + 1) = 2 \alpha_d$ (Theorem 2.1),
   - the mixed-digit width caps $2^{i-d} + \sum_{j=i}^{d-1} 2^{j-d} = 1$ (`eq:why-R`, $R_i D_{i-1} \le R$), and
   - the total digit exponent $(d-1) + \sum_{i=1}^{d-1} 2^{i-d} = d - 2^{1-d}$ (`eq:fixed-bound-anyd`).
2. **Exact Szőnyi 2D & High-Dimensional Mixed-Digit Separation + Sharpened Young Tail Bound (`szonyi_parabola_and_mixed_digit_identities`, `sharpened_young_tail_bound_three_vs_four`):**
   - Proved the universal ring identity $2(y_1 - y_0) - (x_1^2 - x_0^2) = -(x_0 - x_1)^2$ and the mixed-digit product expansion $(D\delta + \tau' - \tau)(D\delta + \tau' + \tau) - D^2\delta^2 = 2 D\delta\tau' + \tau'^2 - \tau^2$.
   - **Tightening of line 818:** Proved $|2D\delta\tau' + \tau'^2 - \tau^2| \le \frac{1}{2} D^2\delta^2 + 3\tau'^2 + \tau^2$ (via $(D\delta \mp 2\tau')^2 \ge 0$), sharpening the paper's conservative $4\tau'^2 + \tau^2$ to $3\tau'^2 + \tau^2$ and tightening the final trace contradiction from $\mathrm{tr}(\delta^2) \le \frac{5}{8h}$ to $\frac{1}{2h} < 1$.
3. **Concrete Finite-Field & Totally-Real Ring Verification + Proposition 3.2 & Lemma 2.7 (`legendre_symbol_pair_product_pigeonhole`, `hilbert_growth_binomial_step_and_f37_witness`, axiom-free):**
   - Verified Szőnyi induced matchings on $\mathbb{F}_{13}^2, \mathbb{F}_{17}^2, \mathbb{F}_{29}^2, \mathbb{F}_{37}^2$, an explicit totally-real product induced matching from $\mathbb{Z}[\sqrt{3}] \to \mathbb{F}_{193}$ ($14^2 \equiv 3 \pmod{193}$), Proposition 3.2's Legendre-symbol triple pigeonhole, and Lemma 2.7's Hilbert-growth double-counting identity.
   - **Gentle typo audit:** Line 370 writes `deg f < (q-1)n - 1` (should be `deg f <= (q-1)n - 1`, i.e. `< (q-1)n` as in Lemma 2.3); line 538 `chooseing` -> `choosing`.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_nikodym_finite_fields_sharp.py`](src/verify_nikodym_finite_fields_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 94ab6cdde5c55a24`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/NikodymFiniteFieldsSharp.lean`](lean/NikodymFiniteFieldsSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`2` axiom-free).
