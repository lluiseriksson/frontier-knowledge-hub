# Sweep #28329 — Duality of an infinite-dimensional diffusion with the Jack parameter (`arXiv:2612.08784`, Cycle #3203)

- **Date:** 2026-12-10
- **Paper:** *Duality of an infinite-dimensional diffusion with the Jack parameter*, `arXiv:2612.08784` (`Probability / Representation Theory (math.PR; math.RT)`)
- **Contribution:** [#25458 — `contributions/2026-12-10_jack_diffusion_duality/NOTE.md`](../contributions/2026-12-10_jack_diffusion_duality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28234` | **Verifier SHA-256:** `f1e8de125b63c452ad10db6c508da0ecb97d3b6509616847f0ff73503f735ae4`
- **Verification:** **CLEAN PASS** — `python -W error verify_jack_diffusion_duality.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true JackDiffusionDuality.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Jack-measure suites confirming Plancherel identities n!*sum d_1 = 1 for n<=3, box-content factor positivity, and exact moment weight q_{(2)} = 1/48
- Formalized 20 Init-only Lean 4.36.0 theorems including equilibrium_eigenfunction_annihilated, admissible_jack_product_pos, and jack_box_hook_positive (ALL_ZERO_BAD)
