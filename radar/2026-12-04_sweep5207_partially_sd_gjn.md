# Sweep #5207 — Partially State-Dependent Generalized Jackson Networks (`arXiv:2612.05658`, Cycle #396)

- **Date:** 2026-12-04
- **Paper:** *Partially state-dependent generalized Jackson network and its heavy traffic limit: Nonstandard semimartingale approaches*, `arXiv:2612.05658` (`math.PR`)
- **Contribution:** [#5062 — `contributions/2026-12-04_partially_sd_gjn/NOTE.md`](../contributions/2026-12-04_partially_sd_gjn/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5232` | **Lemma ID:** `LEM-2026-12-04-333315756`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float Python verifier (`OVERALL: ALL PASS`) (SHA-256 `3238de3ca001ac3f75ad4d67d359a27ad36bbd8a15fa164182dbe585c3a06ef3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Audited App. G-PD line 2296, proving the complete open-network identity x^T beta_k x = p_k0 sum p_ki x_i^2 + (1/2) sum p_ki p_kj (x_i - x_j)^2 + sigS_k^2 ((P - I)^T x)_k^2 and verifying positive Sylvester minors across 2-, 3-, and 4-node networks.
- Simulated an exact Fraction discrete-event trajectory verifying Daley-Miyazawa decomposition N_e(t) = U(t) + M_e(t) + R_e(t) - T_A(0) and Skorohod reflection complementarity L_i dI_i = 0 at every event epoch.
- Verified App. limit-bni drift asymptotics decomposition and optional quadratic covariation polarization / Cauchy-Schwarz modulus bounds.
