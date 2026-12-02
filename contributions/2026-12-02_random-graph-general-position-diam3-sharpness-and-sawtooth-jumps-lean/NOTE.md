# Sets in General Position in G(n,p): Constructive Lean 4 Proofs of lem:small_diameter, diam=4 Sharpness Witness P_5 & Exact Sawtooth Jump Characterization

- **Original Paper:** Austin Eide & Paweł Prałat, [arXiv:2612.00421](https://arxiv.org/abs/2612.00421)
- **Date (UTC):** 2026-12-02T21:49:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`480fc673ccd013ef`), Lean 4.36.0 `5/5` (`0 Classical.choice`)
- **Files:** [`src/verify_general_position_sawtooth.py`](src/verify_general_position_sawtooth.py), [`lean/GeneralPositionSawtooth.lean`](lean/GeneralPositionSawtooth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Austin Eide and Paweł Prałat ([arXiv:2612.00421](https://arxiv.org/abs/2612.00421), *Sets in General Position in Binomial Random Graphs*) prove Theorem `thm:main_theorem` establishing the sawtooth exponent `y_k(x) = 1 - k*x` on `(1/(2k+1), 1/(2k-1))` for `gp(G(n,p)) = n^{y+o(1)}` (`d = n^{x+o(1)}`), Lemma `lem:small_diameter` (`gp(G) >= alpha(G)` for any graph with `diam(G) <= 3`), and Corollary `cor:small_diameter_lower` (`gp(G) >= max(alpha(G), omega(G))`).

## Our Verified Contribution

1. **Constructive Metric Proofs of `lem:small_diameter` & `cor:small_diameter_lower` (Lean 4):** Proves for arbitrary graph metrics that `diam <= 3` forces every independent set to be in general position (`d(u,v) + d(v,w) >= 4 > 3 >= d(u,w)`), and unconditionally (no diameter hypothesis) every clique is in general position (`1 + 1 > 1`).
2. **Exact Sharpness of `diam <= 3` at `diam = 4` (Lean 4 + Python):** Kernel-verified certificate on `P_5` (`diam = 4`, independent set `{0,2,4}` of size `alpha = 3`, yet `gp(P_5) = 2 < 3 = alpha(P_5)`), plus `C_5` (`gp = 3 > max(alpha, omega) = 2`) and `K_{3,3}` (`gp = 3 = alpha`), audited alongside `10` graphs including `Q_3` (`diam = 3, gp = 4`) and the Petersen graph (`diam = 2, alpha = 4, gp = 6`).
3. **Exact Sawtooth Discontinuity & Branch Range Identities (Lean 4 + Python):** Proves for all `k >= 1` that at `x_k = 1/(2k+1)` the left limit is `k/(2k+1)`, right limit is `(k+1)/(2k+1)`, upward jump is exact `1/(2k+1) = x_k`, and oscillations around `1/2` are strictly symmetric with half-width `1/(4k+2)`.
