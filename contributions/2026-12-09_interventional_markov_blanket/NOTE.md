# Local Causal Discovery from Multiple Interventional Datasets with Latent Variables (`arXiv:2612.10686`)

- **Cycle:** `#2479` | **Contrib:** `#20984` | **Sweep:** `#23155`
- **Opportunity ID:** `OPP-2026-12-09-22681`
- **Domain:** `Latent Causal Discovery & Multi-Dataset Interventional Markov Blankets (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_interventional_markov_blanket.py`](./verify_interventional_markov_blanket.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=61c6ab4ec143a30e0b2a5066671af3814d9274b51587eb8023c586bccf909342`
- **Lean 4.36.0 Module:** [`lean/InterventionalMarkovBlanket.lean`](./lean/InterventionalMarkovBlanket.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies parent-child union enclosure Pa cup Ch <= Union MB_i, interventional target conservation, and local-to-global m-separation bounds.

- Verified 3 exact multi-dataset Markov blanket union coverage, m-separation separator localization, and intervention target count checks
- Formalized 20 Init-only Lean 4.36.0 theorems including adj_le_union_mb, spouse_count_exact, and multi_env_overlap_sub (ALL_ZERO_BAD)
