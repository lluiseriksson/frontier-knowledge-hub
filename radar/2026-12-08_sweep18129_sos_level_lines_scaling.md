# Sweep #18129 — 1:2:3 Scaling Relation & Tracy-Widom Upper Tails for (2+1)D SOS Level Lines (`arXiv:2612.07964`, Cycle #1457)

- **Date:** 2026-12-08
- **Paper:** *The 1:2:3 scaling relation for SOS level lines*, `arXiv:2612.07964` (`math.PR`)
- **Contribution:** [#16957 — `contributions/2026-12-08_sos_level_lines_scaling/NOTE.md`](../contributions/2026-12-08_sos_level_lines_scaling/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18159` | **Lemma ID:** `LEM-2026-12-08-333316816`
- **Verification:** **CLEAN PASS** — exact Q 1:2:3 exponents, double-induction ceiling & lattice energy verifier (SHA-256 `166e6b97c44a7554e5dbc030e60af7baca28a3eb5528fcc9924f1c291fba1800`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact 1:2:3 scaling exponents `(1/3, 2/3, 3/3)`: typical height `H_j ~ L^{1/3}`, correlation length `H_j^2 ~ L^{2/3}` in box `Lambda_L`.
- Tracy-Widom upper tail `exp(-c*R^{3/2})` up to `R ~ (log L)^{2/3}` fixes global max tightness `L^{1/3}(log L)^{2/3}`.
- Double-induction parameter bounds verified: base exponent `1/3 - 1/600 = 199/600`, `eta < 1/120`, and nested interval margin `6*eta - eta = 5*eta`.
