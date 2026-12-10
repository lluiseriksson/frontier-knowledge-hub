# Duality of an infinite-dimensional diffusion with the Jack parameter (`arXiv:2612.08784`)

- **Cycle:** `#3203` | **Contrib:** `#25458` | **Sweep:** `#28329`
- **Opportunity ID:** `OPP-2026-12-10-28234`
- **Domain:** `Probability / Representation Theory (math.PR; math.RT)`
- **Python Verifier (`-W error`):** [`verify_jack_diffusion_duality.py`](./verify_jack_diffusion_duality.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f1e8de125b63c452ad10db6c508da0ecb97d3b6509616847f0ff73503f735ae4`
- **Lean 4.36.0 Module:** [`JackDiffusionDuality.lean`](./JackDiffusionDuality.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Jack Plancherel hook-length dimension normalization thm:duality, admissible z-measure shifted-content positivity eq:admissible, and normalized Markov generator duality AF_eta = 0 on equilibrium eq:normalized-generator.

- Verified 3 exact-Q Jack-measure suites confirming Plancherel identities n!*sum d_1 = 1 for n<=3, box-content factor positivity, and exact moment weight q_{(2)} = 1/48
- Formalized 20 Init-only Lean 4.36.0 theorems including equilibrium_eigenfunction_annihilated, admissible_jack_product_pos, and jack_box_hook_positive (ALL_ZERO_BAD)
