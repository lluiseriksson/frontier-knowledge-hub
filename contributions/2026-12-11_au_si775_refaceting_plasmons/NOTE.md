# Quasi-one-dimensional adsorbate-induced refaceting and plasmon evolution mediated by gold atomic wires on Si(775) (`arXiv:2612.17105`)

- **Cycle:** `#3608` | **Contrib:** `#27723` | **Sweep:** `#30959`
- **Opportunity ID:** `OPP-2026-12-11-30419`
- **Domain:** `Mesoscale and Nanoscale Physics (cond-mat.mes-hall); Materials Science (cond-mat.mtrl-sci)`
- **Python Verifier (`-W error`):** [`verify_au_si775_refaceting_plasmons.py`](./verify_au_si775_refaceting_plasmons.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=62a13a85f5ead71b0edcc9c4ca4d5e89dc07742305b3d572a878ca72304b5457`
- **Lean 4.36.0 Module:** [`AuSi775RefacetingPlasmons.lean`](./AuSi775RefacetingPlasmons.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Au-adsorbate driven refaceting cascade (775)->(332)->(553)->(331) on vicinal Si(775) & anisotropic Fano-Lorentzian HREELS plasmon profile (eq2): exact monotone miscut cos^2(theta) ordering wrt (111) [1 > 361/369 > 64/66 > 169/177 > 49/57] and 0.40 ML coexistence threshold.

- Verified 3 exact-Q surface-physics suites confirming exact Miller-index miscut progression, asymmetric Fano plasmon peak evaluation, and 2/5 ML (111) coexistence threshold
- Formalized 20 Init-only Lean 4.36.0 theorems including miscut_chain_775_gt_332, miscut_chain_332_gt_553, and miscut_chain_553_gt_331 (ALL_ZERO_BAD)
