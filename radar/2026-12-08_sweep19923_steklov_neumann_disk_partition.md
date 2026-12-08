# Sweep #19923 — Optimal boundary partitions for the first Steklov-Neumann eigenvalue of the disk (`arXiv:2612.11040`, Cycle #1916)

- **Date:** 2026-12-08
- **Paper:** *Optimal boundary partitions for the first Steklov-Neumann eigenvalue of the disk*, `arXiv:2612.11040` (`Spectral Geometry (math.SP)`)
- **Contribution:** [#18427 — `contributions/2026-12-08_steklov_neumann_disk_partition/NOTE.md`](../contributions/2026-12-08_steklov_neumann_disk_partition/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19953` | **Verifier SHA-256:** `dfac7898355db0ed1ae0010dd9e24c7067941067e391faf375c6492ff7f90999`
- **Verification:** **CLEAN PASS** — `python -W error verify_steklov_neumann_disk_partition.py` -> `CHECKS=29`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SteklovNeumannDiskPartition.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 29 exact-Q Rayleigh quotient, Fourier decay, and boundary rearrangement exchange checks
- Formalized 20 Init-only Lean 4.36.0 theorems covering Rayleigh inverse bounds, 4-point exchange inequalities, and H^1 energy non-negativity (ALL_ZERO_BAD)
