# Sweep #30901 — MatterGen2: Inverse design of inorganic materials with up to 100 atoms (`arXiv:2612.17224`, Cycle #3550)

- **Date:** 2026-12-11
- **Paper:** *MatterGen2: Inverse design of inorganic materials with up to 100 atoms*, `arXiv:2612.17224` (`Materials Science (cond-mat.mtrl-sci); Artificial Intelligence (cs.AI); Machine Learning (cs.LG)`)
- **Contribution:** [#27665 — `contributions/2026-12-11_mattergen2_inverse_inorganic_design/NOTE.md`](../contributions/2026-12-11_mattergen2_inverse_inorganic_design/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30361` | **Verifier SHA-256:** `3e0e579c92ca7bf3f97bc4b76230997dfa15920fe064de3837c62fa7acb8f0ac`
- **Verification:** **CLEAN PASS** — `python -W error verify_mattergen2_inverse_inorganic_design.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MatterGen2InverseDesign.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q materials-diffusion suites confirming step/batch constraints, strict joint dielectric filtering, and smoothed importance weights
- Formalized 20 Init-only Lean 4.36.0 theorems including batch_limit_n100_b150, dielectric_box_strictly_weaker_than_prod, and element_corruption_weights_unity (ALL_ZERO_BAD)
