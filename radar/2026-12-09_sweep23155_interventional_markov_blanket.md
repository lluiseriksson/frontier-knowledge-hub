# Sweep #23155 — Local Causal Discovery from Multiple Interventional Datasets with Latent Variables (`arXiv:2612.10686`, Cycle #2479)

- **Date:** 2026-12-09
- **Paper:** *Local Causal Discovery from Multiple Interventional Datasets with Latent Variables*, `arXiv:2612.10686` (`Latent Causal Discovery & Multi-Dataset Interventional Markov Blankets (cs.LG)`)
- **Contribution:** [#20984 — `contributions/2026-12-09_interventional_markov_blanket/NOTE.md`](../contributions/2026-12-09_interventional_markov_blanket/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22681` | **Verifier SHA-256:** `61c6ab4ec143a30e0b2a5066671af3814d9274b51587eb8023c586bccf909342`
- **Verification:** **CLEAN PASS** — `python -W error verify_interventional_markov_blanket.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true InterventionalMarkovBlanket.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact multi-dataset Markov blanket union coverage, m-separation separator localization, and intervention target count checks
- Formalized 20 Init-only Lean 4.36.0 theorems including adj_le_union_mb, spouse_count_exact, and multi_env_overlap_sub (ALL_ZERO_BAD)
