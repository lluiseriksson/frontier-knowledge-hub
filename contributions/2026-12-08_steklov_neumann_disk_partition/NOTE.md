# Optimal boundary partitions for the first Steklov-Neumann eigenvalue of the disk (`arXiv:2612.11040`)

- **Cycle:** `#1916` | **Contrib:** `#18427` | **Sweep:** `#19923`
- **Opportunity ID:** `OPP-2026-12-08-19953`
- **Domain:** `Spectral Geometry (math.SP)`
- **Python Verifier (`-W error`):** [`verify_steklov_neumann_disk_partition.py`](./verify_steklov_neumann_disk_partition.py) — `CHECKS=29`, `OVERALL: ALL PASS`, `CERT_SHA256=dfac7898355db0ed1ae0010dd9e24c7067941067e391faf375c6492ff7f90999`
- **Lean 4.36.0 Module:** [`lean/SteklovNeumannDiskPartition.lean`](./lean/SteklovNeumannDiskPartition.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Maximizes and minimizes the first mixed Steklov-Neumann eigenvalue sigma_1 on the unit disk via symmetric two-arc Fourier rearrangements and Rayleigh quotients.

- Verified 29 exact-Q Rayleigh quotient, Fourier decay, and boundary rearrangement exchange checks
- Formalized 20 Init-only Lean 4.36.0 theorems covering Rayleigh inverse bounds, 4-point exchange inequalities, and H^1 energy non-negativity (ALL_ZERO_BAD)
