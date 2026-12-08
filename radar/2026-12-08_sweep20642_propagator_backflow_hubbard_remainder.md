# Sweep #20642 — Propagator Backflow: Fermionic Wave Functions from Configuration-Conditioned Imaginary-Time Evolution (`arXiv:2612.11302`, Cycle #2190)

- **Date:** 2026-12-08
- **Paper:** *Propagator Backflow: Fermionic Wave Functions from Configuration-Conditioned Imaginary-Time Evolution*, `arXiv:2612.11302` (`Strongly Correlated Fermions & Hubbard Backflow (cond-mat.str-el)`)
- **Contribution:** [#18856 — `contributions/2026-12-08_propagator_backflow_hubbard_remainder/NOTE.md`](../contributions/2026-12-08_propagator_backflow_hubbard_remainder/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20672` | **Verifier SHA-256:** `82b877e247c8005b61883f891a5f6fac0aca304b88489b4d4a516d0ba5326653`
- **Verification:** **CLEAN PASS** — `python -W error verify_propagator_backflow_hubbard_remainder.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PropagatorBackflowHubbardRemainder.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exhaustively across all 16 binary spin pairs that Hartree-subtracted Hubbard remainder factors identically
- Formalized 20 Init-only Lean 4.36.0 theorems including hubbard_hartree_decomp, remOmega_le_one, and remOmega_diag (ALL_ZERO_BAD)
