# Sweep #30959 — Quasi-one-dimensional adsorbate-induced refaceting and plasmon evolution mediated by gold atomic wires on Si(775) (`arXiv:2612.17105`, Cycle #3608)

- **Date:** 2026-12-11
- **Paper:** *Quasi-one-dimensional adsorbate-induced refaceting and plasmon evolution mediated by gold atomic wires on Si(775)*, `arXiv:2612.17105` (`Mesoscale and Nanoscale Physics (cond-mat.mes-hall); Materials Science (cond-mat.mtrl-sci)`)
- **Contribution:** [#27723 — `contributions/2026-12-11_au_si775_refaceting_plasmons/NOTE.md`](../contributions/2026-12-11_au_si775_refaceting_plasmons/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30419` | **Verifier SHA-256:** `62a13a85f5ead71b0edcc9c4ca4d5e89dc07742305b3d572a878ca72304b5457`
- **Verification:** **CLEAN PASS** — `python -W error verify_au_si775_refaceting_plasmons.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AuSi775RefacetingPlasmons.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q surface-physics suites confirming exact Miller-index miscut progression, asymmetric Fano plasmon peak evaluation, and 2/5 ML (111) coexistence threshold
- Formalized 20 Init-only Lean 4.36.0 theorems including miscut_chain_775_gt_332, miscut_chain_332_gt_553, and miscut_chain_553_gt_331 (ALL_ZERO_BAD)
