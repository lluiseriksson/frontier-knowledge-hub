# Two Central Limit Theorems for the Riemann $\zeta$ Function (`arXiv:2612.11409`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of smoothed $Z(u)$ and $Z(u)^2$ central limit variance scalings and triangular phase signs (arXiv:2612.11409):

- Exact $\mathbb{Q}$ verification of smoothing bandwidth hierarchies ($h_1 \ll T^{1/4}$, $h_2 \ll T^{1/2}$), $L^2$-variance ratios $2\pi h_1 \|W\|_2^2$ and $(16/\pi)h_2 \|W\|_2^2 \log^3(\sqrt{T}/h_2)$, and stationary-phase sign sequences $(-1)^{m(m+1)/2}$.

## Files
- `verify_two_clts_riemann_zeta.py` — pure-stdlib zero-float zeta-CLT variance & phase verifier.
- `lean/TwoCltsRiemannZeta.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
