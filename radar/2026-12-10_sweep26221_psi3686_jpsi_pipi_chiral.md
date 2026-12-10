# Sweep #26221 — Threshold structure and angular distribution of psi(3686) -> J/psi pi^0 pi^0 in the chiral unitary approach (`arXiv:2612.09635`, Cycle #2875)

- **Date:** 2026-12-10
- **Paper:** *Threshold structure and angular distribution of psi(3686) -> J/psi pi^0 pi^0 in the chiral unitary approach*, `arXiv:2612.09635` (`Hadron Physics & Chiral Unitary Theory, Charmonium Decays (hep-ph)`)
- **Contribution:** [#23640 — `contributions/2026-12-10_psi3686_jpsi_pipi_chiral/NOTE.md`](../contributions/2026-12-10_psi3686_jpsi_pipi_chiral/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26126` | **Verifier SHA-256:** `3239054bc5be1d17dc3a5564f5883635592533d06e59a0bf7c0ea8c28849213c`
- **Verification:** **CLEAN PASS** — `python -W error verify_psi3686_chiral_weights.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Psi3686ChiralWeights.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering neutral-channel meson production traces, Weinberg-Tomozawa kernel ratios, and exact Kallen threshold factorizations
- Formalized 20 Init-only Lean 4.36.0 theorems including neutral_trace_p_sq_diag, kallen_equal_mass_identity, and kallen_above_threshold_pos (ALL_ZERO_BAD)
