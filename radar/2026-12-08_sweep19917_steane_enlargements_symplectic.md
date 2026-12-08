# Sweep #19917 — Steane-Like Enlargements Without Self-Orthogonality Via The Symplectic Product (`arXiv:2612.11065`, Cycle #1910)

- **Date:** 2026-12-08
- **Paper:** *Steane-Like Enlargements Without Self-Orthogonality Via The Symplectic Product*, `arXiv:2612.11065` (`Quantum Error Correction & Symplectic Codes (cs.IT)`)
- **Contribution:** [#18421 — `contributions/2026-12-08_steane_enlargements_symplectic/NOTE.md`](../contributions/2026-12-08_steane_enlargements_symplectic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19947` | **Verifier SHA-256:** `8f50b3cfc4c86a5ec0479aa1a99fa7e4279179d4bb6c63681f083d2b60c3b0e9`
- **Verification:** **CLEAN PASS** — `python -W error verify_steane_enlargements_symplectic.py` -> `CHECKS=227`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SteaneEnlargementsSymplectic.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact finite-field [7,4,3]->[[7,2]]_2 Hamming enlargement, explicit F_3 non-self-orthogonal AJ = J A^t code construction, and F_2 even-characteristic alternating obstructions
- Formalized 20 Init-only Lean 4.36.0 theorems for dual-containing dimension balance n <= k+k_2, mod-2 alternating diagonal zeros, and CSS/Hamming parameters (ALL_ZERO_BAD)
