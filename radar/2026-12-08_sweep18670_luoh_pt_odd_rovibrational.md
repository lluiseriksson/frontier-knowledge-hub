# Sweep #18670 — P,T-Odd eEDM & MQM Polarization Coefficients in Bending LuOH+ (`arXiv:2612.09225`, Cycle #1553)

- **Date:** 2026-12-08
- **Paper:** *Effect of hydroxyl ligand deformation on P,T-odd parameters in LuOH+*, `arXiv:2612.09225` (`Atomic & Molecular Physics / Fundamental Symmetries & EDM Searches (physics.atom-ph, hep-ph)`)
- **Contribution:** [#17403 — `contributions/2026-12-08_luoh_pt_odd_rovibrational/NOTE.md`](../contributions/2026-12-08_luoh_pt_odd_rovibrational/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18700` | **Lemma ID:** `LEM-2026-12-08-333316912`
- **Verification:** **CLEAN PASS** — python -W error verify_luoh_pt_odd_rovibrational.py -> CHECKS=63/63, OVERALL: ALL PASS; lean -DwarningAsError=true LuohPtOddRovibrational.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `282e7d3f02394ec66ee0f0a90d5f19ca560ecdbd4b06a979d8b9ecf4935546b8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact spin-algebra verification of ^{175}LuOH^+ basis quantum numbers I_Lu=7/2 (x8), I_H=1/2 (x2), omega - m = Omega = +/-1/2, and hyperfine rotational multiplicities
Exact Pythagorean two-level Stark parity l-doublet eigenvector diagonalization verifying Hellmann-Feynman polarization P_e = -<sigma_x> = dE / lam over Q
Exact 2-level linear algebraic separation of eEDM (d_e E_eff) and nuclear MQM (M W_M) contributions from differential hyperfine polarization measurements
