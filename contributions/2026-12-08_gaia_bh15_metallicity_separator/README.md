# Cycle #2096 — Gaia BH15 Piecewise-Linear Alpha-Metallicity Separator Continuity & Bounds (`arXiv:2612.11680`)

- **Paper:** Tom Wagg, Danny Horta, Adrian M. Price-Whelan, Andrew R. Casey, Alexander Ji, Vedant Chandra, *Gaia BH15: an ancient, massive, proto-Milky Way black hole*, [`arXiv:2612.11680`](https://arxiv.org/abs/2612.11680) (`astro-ph.GA`, `astro-ph.HE`, `astro-ph.SR`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_gaia_bh15_metallicity_separator.py`](./verify_gaia_bh15_metallicity_separator.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/GaiaBh15MetallicitySeparator.lean`](./lean/GaiaBh15MetallicitySeparator.lean)

## Verified Core Results
1. **Piecewise-Linear `[alpha/Fe]` Boundary (`eq:alpha_separator`):** Exact rational checks on `s([M/H]) = clip(0.15 - 0.238([M/H] + 0.3), 0.05, 0.15)` at boundaries `[M/H] = -0.3` (`s = 0.15`), `[M/H] = +0.12` (`s = 0.05004 >= 0.05`), and full interval monotonicity (`[0.05, 0.15]` decreasing).
