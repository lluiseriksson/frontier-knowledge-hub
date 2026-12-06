# Sweep #11909 — Mod-p Milnor K-Theory Splitting and Bhaskhar-Haase Brauer Dimension Bounds (`arXiv:2510.03603`, Cycle #1022)

- **Date:** 2026-12-06
- **Paper:** *On Milnor K-theory in the imperfect residue case and applications to period-index problems*, `arXiv:2510.03603` (`Milnor K-Theory, Brauer Groups & Galois Cohomology`)
- **Contribution:** [#11178 — `contributions/2026-12-06_srimathy_milnor_k_period_index/NOTE.md`](../contributions/2026-12-06_srimathy_milnor_k_period_index/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11939` | **Lemma ID:** `LEM-2026-12-06-333316381`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_srimathy_milnor_k_period_index.py`, `-W error`, 248 checks: exact pseudo-rank bounds, p-th power symbol killing in U^{(1)} mod p^2 & Hilbert symbol checks) + Lean 4.36.0 (`SrimathyMilnorKPeriodIndex.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e158179002e53bfc3d9528050425a3d9228e647c1eb0c1d9f1f4309dc3ee692e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Vanishing on Pseudo-Perfect Extensions: proves Res^i_{L/K}: K_i(K)/p -> K_i(L)/p is zero for i >= 2 when p != 2 (isolating the Br(kappa)[2] obstruction at p=2, i=2).
- Resolution of Bhaskhar-Haase Conjecture: proves Br_p dim(K) <= R_p(kappa) + 1 and uniform semi-global bound Br_p dim(K(C)) <= R_ps(K) + 1.
