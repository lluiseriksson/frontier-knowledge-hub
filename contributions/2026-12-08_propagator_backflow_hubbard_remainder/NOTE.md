# Propagator Backflow: Fermionic Wave Functions from Configuration-Conditioned Imaginary-Time Evolution (`arXiv:2612.11302`)

- **Cycle:** `#2190` | **Contrib:** `#18856` | **Sweep:** `#20642`
- **Opportunity ID:** `OPP-2026-12-08-20672`
- **Domain:** `Strongly Correlated Fermions & Hubbard Backflow (cond-mat.str-el)`
- **Python Verifier (`-W error`):** [`verify_propagator_backflow_hubbard_remainder.py`](./verify_propagator_backflow_hubbard_remainder.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=82b877e247c8005b61883f891a5f6fac0aca304b88489b4d4a516d0ba5326653`
- **Lean 4.36.0 Module:** [`lean/PropagatorBackflowHubbardRemainder.lean`](./lean/PropagatorBackflowHubbardRemainder.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Hubbard-Hartree remainder decomposition R_x = H - h_x, diagonal vanishing R_x(x) = 0, and omega_i in {-1, 0, 1}.

- Verified exhaustively across all 16 binary spin pairs that Hartree-subtracted Hubbard remainder factors identically
- Formalized 20 Init-only Lean 4.36.0 theorems including hubbard_hartree_decomp, remOmega_le_one, and remOmega_diag (ALL_ZERO_BAD)
