# Sharp Warped Product Spectral Splitting: Constructive Lean 4 Exact Unitary Potential Collapse V_eff = (3-n)(ln phi)'', n=3 Uniqueness & Gauss-Codazzi Umbilicity

- **Original Paper:** Stefano Mannella & Marco Pozzetta, [arXiv:2612.02254](https://arxiv.org/abs/2612.02254)
- **Date (UTC):** 2026-12-03T02:44:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`70a432dc5de362bb`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_warped_spectral_splitting.py`](src/verify_warped_spectral_splitting.py), [`lean/WarpedSpectralSplitting.lean`](lean/WarpedSpectralSplitting.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Stefano Mannella and Marco Pozzetta ([arXiv:2612.02254](https://arxiv.org/abs/2612.02254), *Sharp warped product spectral splitting and applications*) prove that a complete non-compact 3-manifold with at least two ends satisfying `lambda_1(-2 Delta + lambda_Ric) >= 0` splits as a warped product, whereas the analogous critical parameter `gamma_n = 4/(n-1)` fails in every dimension `n != 3` (including `n = 2`), with applications to `delta`-stable CMC and minimal 3-dimensional immersions.

## Our Verified Contribution

1. **Exact Unitary Potential Collapse `V_eff = (3-n)(ln phi)''`, Sharp `n=3` Uniqueness & Sign-Flip Obstruction (Lean 4 `4/4`, `0 Classical.choice`):** Conjugating the radial warped-product spectral Ricci operator `-gamma_n Delta + Ric(d_t, d_t)` by `phi^{-(n-1)/2}` at critical `gamma_n = 4/(n-1)`, proves constructively: (a) exact cleared potential collapse `2 C_{phi''} (phi'' phi) + C_{(phi')^2} (phi')^2 = 4(n-1)(3-n)(phi'' phi - (phi')^2)` (equivalently `V_eff = (3-n)(ln phi)''`); (b) sharp dimensional uniqueness: for `n >= 2`, both potential coefficients vanish simultaneously **if and only if `n = 3`** (`gamma_3 = 2`); (c) exact sign flip for strictly log-convex warping: `V_eff > 0` at `n = 2`, `V_eff = 0` at `n = 3`, and `V_eff < 0` for every `n >= 4`; and (d) exact 3D Gauss-Codazzi umbilicity identity `3(k1^2 + k2^2 + k3^2) - (k1+k2+k3)^2 = (k1-k2)^2 + (k2-k3)^2 + (k3-k1)^2 >= 0`.
2. **Exact Dimensional Dichotomy & Umbilicity Audit (Python `0/0/0`):** Audits `29` dimensions (`n = 2..30`), `40` warping profile evaluations, global uniqueness `(n, gamma) = (3, 2)` over `n = 2..49`, and Gauss-Codazzi Lagrange identities.
