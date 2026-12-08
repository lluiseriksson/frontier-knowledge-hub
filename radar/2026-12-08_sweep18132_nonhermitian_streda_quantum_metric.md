# Sweep #18132 — Streda-Type Quantum Metric Relation from Non-Hermitian Gauge Fields (`arXiv:2612.07854`, Cycle #1460)

- **Date:** 2026-12-08
- **Paper:** *Quantum geometry from non-Hermitian gauge fields: A Streda-type relation for the quantum metric*, `arXiv:2612.07854` (`cond-mat.mes-hall`)
- **Contribution:** [#16960 — `contributions/2026-12-08_nonhermitian_streda_quantum_metric/NOTE.md`](../contributions/2026-12-08_nonhermitian_streda_quantum_metric/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18162` | **Lemma ID:** `LEM-2026-12-08-333316819`
- **Verification:** **CLEAN PASS** — exact Q 2-site similarity H_lam & QGT covariance verifier (SHA-256 `5e211e26d7b6b211ccb6b423b13aa15c2b4e910bfca1176ff520ddd50a2ceb91`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Curl-free imaginary gauge kappa = lam * grad(w) acts as similarity transform H_lam = e^{lam Nw} H e^{-lam Nw}, preserving real spectrum.
- Right ground-state expectation obeys d<O>_R/d(lam)|_0 = 2*Cov(O, Nw), yielding dP_R^a/dkappa^b = 2*g_{ab} and delta n_R = -2*g_{ab} d_a kappa^b.
- Factor i in linear-response coupling selects symmetric metric Re(Q_{ab}) vs antisymmetric Berry curvature Im(Q_{ab}) with zero net pumping.
