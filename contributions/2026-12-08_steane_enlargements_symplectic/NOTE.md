# Steane-Like Enlargements Without Self-Orthogonality Via The Symplectic Product (`arXiv:2612.11065`)

- **Cycle:** `#1910` | **Contrib:** `#18421` | **Sweep:** `#19917`
- **Opportunity ID:** `OPP-2026-12-08-19947`
- **Domain:** `Quantum Error Correction & Symplectic Codes (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_steane_enlargements_symplectic.py`](./verify_steane_enlargements_symplectic.py) — `CHECKS=227`, `OVERALL: ALL PASS`, `CERT_SHA256=8f50b3cfc4c86a5ec0479aa1a99fa7e4279179d4bb6c63681f083d2b60c3b0e9`
- **Lean 4.36.0 Module:** [`lean/SteaneEnlargementsSymplectic.lean`](./lean/SteaneEnlargementsSymplectic.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Generalizes Steane enlargements to non-self-orthogonal codes C^perp subset C_2 with AJ = J A^t, yielding [[n, k + k_2 - n]]_q stabilizer codes and classifying solvable nonsingular symmetric matrices J.

- Verified exact finite-field [7,4,3]->[[7,2]]_2 Hamming enlargement, explicit F_3 non-self-orthogonal AJ = J A^t code construction, and F_2 even-characteristic alternating obstructions
- Formalized 20 Init-only Lean 4.36.0 theorems for dual-containing dimension balance n <= k+k_2, mod-2 alternating diagonal zeros, and CSS/Hamming parameters (ALL_ZERO_BAD)
