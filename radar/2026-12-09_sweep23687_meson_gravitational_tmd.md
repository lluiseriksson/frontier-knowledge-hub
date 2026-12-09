# Sweep #23687 — Gravitational transverse-momentum distributions and mechanical properties of pseudoscalar mesons (`arXiv:2612.10459`, Cycle #2566)

- **Date:** 2026-12-09
- **Paper:** *Gravitational transverse-momentum distributions and mechanical properties of pseudoscalar mesons*, `arXiv:2612.10459` (`Hadron Structure, Gravitational TMDs & Light-Front Sudakov Algebra (hep-ph)`)
- **Contribution:** [#21456 — `contributions/2026-12-09_meson_gravitational_tmd/NOTE.md`](../contributions/2026-12-09_meson_gravitational_tmd/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23592` | **Verifier SHA-256:** `4c8ea8ff2f531ea6427c90ffae52370099b92e3c2ce3adbf512b9b10875253eb`
- **Verification:** **CLEAN PASS** — `python -W error verify_meson_gravitational_tmd.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MesonGravitationalTmd.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Sudakov basis orthogonality, twist projection trace, and EMT symmetric/antisymmetric decomposition checks
- Formalized 20 Init-only Lean 4.36.0 theorems including emt_sym_anti_reconstruct, emt_sym_anti_cancel, and lightcone_dot_comm (ALL_ZERO_BAD)
