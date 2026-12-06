# Sweep #11917 — Page-Independent Local Degree Bounds for FI-Module Spectral Sequences (`arXiv:2509.23998`, Cycle #1030)

- **Date:** 2026-12-06
- **Paper:** *Local degrees of FI-modules through spectral sequences*, `arXiv:2509.23998` (`Representation Stability, FI-Modules & Spectral Sequences`)
- **Contribution:** [#11186 — `contributions/2026-12-06_bahran_fi_spectral_local_degrees/NOTE.md`](../contributions/2026-12-06_bahran_fi_spectral_local_degrees/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11947` | **Lemma ID:** `LEM-2026-12-06-333316389`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bahran_fi_spectral_local_degrees.py`, `-W error`, 39 checks: exact FI difference-operator Pascal collapse & Bahran C_k page-independent spectral sequence bounds) + Lean 4.36.0 (`BahranFiSpectralLocalDegrees.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `6ca5ca15684c1c4991c01917b5cd8e3e4ef719e938dcb4847596db320229f6ed`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Page-Independent Spectral Sequence Bounds (Thms. A-B): bounds h^0(V_r^k), h^1(V_r^k), and Castelnuovo-Mumford regularity independently of page number r.
- Higher Local Cohomology Control: pairs h^j(V) <= max(-1, 2*delta(V)-2j+2) for j >= 2 with sharp initial-page propagation.
