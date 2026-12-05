# Sweep #6526 — Equational Axiomatisation of Metrically Complete l-Groups & MV-Algebras (`arXiv:2611.41311`, Cycle #494)

- **Date:** 2026-12-05
- **Paper:** *An equational axiomatisation of metrically complete lattice-ordered groups*, `arXiv:2611.41311` (`math.LO / math.GR`)
- **Contribution:** [#6313 — `contributions/2026-12-05_metrically_complete_l_groups/NOTE.md`](../contributions/2026-12-05_metrically_complete_l_groups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6551` | **Lemma ID:** `LEM-2026-12-05-333315854`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `5b9b9514bdcfec8051ca14447af10596ff6a897fc5736850b420ea71dbee85a0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 1,053 MV/cancellation/2-Lipschitz checks, 676 a-map denominator divisibility checks, and 1,020 exact rational theta_n(x) truncation identities.
Audited rho_n fast regularization, all T_n (n=0..4) piecewise-linear ramps f_{n,k} (1,023 checks), 436 dyadic separation witnesses for |a-b|>1/2^{n-1}, and the 6 finite axioms (B1)-(B6).
Proved 20 constructive zero-axiom Lean 4.36.0 theorems covering MV De Morgan laws, Chang triangle inequality, theta rewrite equivalence, s/p 2-Lipschitz bounds, and dyadic separation, reaching 8,840 total theorems.
